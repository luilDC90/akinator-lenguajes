from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List, Dict, Optional
import json
import math

from . import models, schemas
from .database import get_db, init_db, engine

app = FastAPI(title="Akinator de Tecnologías")

# Configurar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def startup_event():
    init_db()


def calculate_question_balance(
    db: Session,
    question_id: int,
    possible_tech_ids: List[int]
) -> Dict:
    """
    Calcula el balance de una pregunta para un conjunto de tecnologías.

    Retorna:
    - count_yes: cantidad de tecnologías que responden Sí
    - count_no: cantidad de tecnologías que responden No
    - count_unknown: cantidad sin información
    - balance_score: MIN(yes,no) / MAX(yes,no) - cercano a 1.0 es ideal (50/50)
    - entropy: entropía de información - valores altos indican mejor división
    """
    count_yes = 0
    count_no = 0
    count_unknown = 0

    for tech_id in possible_tech_ids:
        stmt = models.technology_characteristics.select().where(
            (models.technology_characteristics.c.technology_id == tech_id) &
            (models.technology_characteristics.c.characteristic_id == question_id)
        )
        result = db.execute(stmt).fetchone()

        if result is None:
            count_unknown += 1
        elif result.value == True:
            count_yes += 1
        else:
            count_no += 1

    # Para el balance, solo consideramos yes/no (unknown no filtra)
    total_defined = count_yes + count_no

    if total_defined == 0:
        # Si no hay información definida, esta pregunta no sirve
        return {
            "count_yes": count_yes,
            "count_no": count_no,
            "count_unknown": count_unknown,
            "balance_score": 0.0,
            "entropy": 0.0
        }

    # Balance score: ideal cuando yes ≈ no (cercano a 1.0)
    if count_yes == 0 or count_no == 0:
        balance_score = 0.0
    else:
        balance_score = min(count_yes, count_no) / max(count_yes, count_no)

    # Entropía de información: -Σ(p * log2(p))
    # Máxima cuando la distribución es 50/50
    p_yes = count_yes / total_defined if total_defined > 0 else 0
    p_no = count_no / total_defined if total_defined > 0 else 0

    entropy = 0.0
    if p_yes > 0:
        entropy -= p_yes * math.log2(p_yes)
    if p_no > 0:
        entropy -= p_no * math.log2(p_no)

    return {
        "count_yes": count_yes,
        "count_no": count_no,
        "count_unknown": count_unknown,
        "balance_score": balance_score,
        "entropy": entropy
    }


def select_best_question(
    db: Session,
    possible_tech_ids: List[int],
    asked_question_ids: List[int]
) -> Optional[models.Characteristic]:
    """
    Selecciona la mejor pregunta basándose en balance score, entropía y cobertura.

    Estrategia:
    1. Excluir preguntas ya hechas
    2. Calcular balance_score y cobertura para cada pregunta restante
    3. Seleccionar la pregunta con mejor score combinado:
       - Balance: qué tan equilibrada es la división (50/50 = ideal)
       - Cobertura: % de tecnologías con información definida
       - Score = balance_score * coverage_ratio
    """
    # Obtener todas las preguntas no realizadas
    available_questions = db.query(models.Characteristic).filter(
        ~models.Characteristic.id.in_(asked_question_ids)
    ).all()

    if not available_questions:
        return None

    best_question = None
    best_score = -1.0
    total_techs = len(possible_tech_ids)

    for question in available_questions:
        balance_info = calculate_question_balance(
            db, question.id, possible_tech_ids
        )

        # Cobertura: % de tecnologías que tienen información definida
        defined = balance_info["count_yes"] + balance_info["count_no"]
        coverage_ratio = defined / total_techs if total_techs > 0 else 0

        # Score combinado: balance * cobertura
        # Una pregunta con balance perfecto pero solo 2 tecnologías definidas:
        #   balance=1.0, coverage=2/36=0.056 → score=0.056 (bajo)
        # Una pregunta con buen balance y muchas tecnologías:
        #   balance=0.636, coverage=36/36=1.0 → score=0.636 (alto)

        # Requiere al menos 30% de cobertura para ser considerada
        if coverage_ratio < 0.3:
            continue

        score = balance_info["balance_score"] * coverage_ratio

        # Bonus por entropía alta (opcional)
        # score = score * (1 + balance_info["entropy"] * 0.1)

        if score > best_score:
            best_score = score
            best_question = question

    return best_question


@app.get("/")
def read_root():
    return {"message": "Akinator de Tecnologías API"}


@app.post("/game/start", response_model=schemas.StartGameResponse)
def start_game(db: Session = Depends(get_db)):
    """Inicia un nuevo juego"""
    # Obtener todas las tecnologías
    technologies = db.query(models.Technology).all()
    if not technologies:
        raise HTTPException(status_code=404, detail="No hay tecnologías en la base de datos")

    tech_ids = [tech.id for tech in technologies]

    # Seleccionar la mejor primera pregunta (la que mejor divide el conjunto completo)
    first_question = select_best_question(db, tech_ids, [])
    if not first_question:
        raise HTTPException(status_code=404, detail="No hay preguntas en la base de datos")

    # Crear nueva sesión de juego
    session = models.GameSession(
        current_question_id=first_question.id,
        answers=json.dumps([]),
        possible_technologies=json.dumps(tech_ids),
        status="active"
    )
    db.add(session)
    db.commit()
    db.refresh(session)

    return {
        "session_id": session.id,
        "question": first_question.question,
        "question_description": first_question.description
    }


@app.post("/game/answer", response_model=schemas.GameSessionResponse)
def answer_question(answer_req: schemas.AnswerRequest, db: Session = Depends(get_db)):
    """Procesa una respuesta y devuelve la siguiente pregunta o el resultado"""
    session = db.query(models.GameSession).filter(
        models.GameSession.id == answer_req.session_id
    ).first()

    if not session:
        raise HTTPException(status_code=404, detail="Sesión no encontrada")

    if session.status != "active":
        raise HTTPException(status_code=400, detail="La sesión ya terminó")

    # Obtener datos actuales
    answers = json.loads(session.answers)
    possible_tech_ids = json.loads(session.possible_technologies)
    current_question = db.query(models.Characteristic).filter(
        models.Characteristic.id == session.current_question_id
    ).first()

    # Guardar la respuesta
    answers.append({
        "question_id": current_question.id,
        "answer": answer_req.answer
    })

    # Filtrar tecnologías basándose en la respuesta
    new_possible = []

    # Si la respuesta es "No sé" (None), mantener todas las tecnologías
    if answer_req.answer is None:
        new_possible = possible_tech_ids.copy()
    else:
        # Filtrar solo si el usuario respondió Sí o No
        for tech_id in possible_tech_ids:
            # Verificar si esta tecnología tiene la característica definida
            stmt = models.technology_characteristics.select().where(
                (models.technology_characteristics.c.technology_id == tech_id) &
                (models.technology_characteristics.c.characteristic_id == current_question.id)
            )
            result = db.execute(stmt).fetchone()

            # LÓGICA MEJORADA:
            # - Si NO hay relación definida: MANTENER la tecnología (no sabemos si aplica o no)
            # - Si HAY relación y el valor coincide: MANTENER
            # - Si HAY relación y el valor NO coincide: ELIMINAR
            if result is None:
                # No hay información sobre esta característica, mantener la tecnología
                new_possible.append(tech_id)
            elif result.value == answer_req.answer:
                # La respuesta coincide, mantener
                new_possible.append(tech_id)

    # Si no quedan tecnologías, el jugador gana
    if len(new_possible) == 0:
        session.status = "won"
        session.possible_technologies = json.dumps([])
        session.answers = json.dumps(answers)
        db.commit()

        return {
            "session_id": session.id,
            "question": None,
            "question_description": None,
            "status": "won",
            "possible_count": 0,
            "result": None
        }

    # MÍNIMO DE PREGUNTAS: Solo adivinar después de al menos 5 preguntas
    # Esto hace el juego más interesante y educativo
    MIN_QUESTIONS = 5

    # Si queda solo una tecnología Y hemos hecho suficientes preguntas, adivinamos
    if len(new_possible) == 1 and len(answers) >= MIN_QUESTIONS:
        tech = db.query(models.Technology).filter(
            models.Technology.id == new_possible[0]
        ).first()
        session.status = "guessed"
        session.possible_technologies = json.dumps(new_possible)
        session.answers = json.dumps(answers)
        db.commit()

        return {
            "session_id": session.id,
            "question": None,
            "question_description": None,
            "status": "guessed",
            "possible_count": 1,
            "result": schemas.Technology.from_orm(tech)
        }

    # Si quedan pocas tecnologías (2-3) y hemos hecho bastantes preguntas (8+), adivinamos
    if len(new_possible) <= 3 and len(answers) >= 8:
        tech = db.query(models.Technology).filter(
            models.Technology.id == new_possible[0]
        ).first()
        session.status = "guessed"
        session.possible_technologies = json.dumps(new_possible)
        session.answers = json.dumps(answers)
        db.commit()

        return {
            "session_id": session.id,
            "question": None,
            "question_description": None,
            "status": "guessed",
            "possible_count": len(new_possible),
            "result": schemas.Technology.from_orm(tech)
        }

    # Seleccionar la mejor siguiente pregunta (la que mejor divide las tecnologías restantes)
    asked_question_ids = [a["question_id"] for a in answers]
    next_question = select_best_question(db, new_possible, asked_question_ids)

    if not next_question:
        # No hay más preguntas, devolver una de las posibles
        tech = db.query(models.Technology).filter(
            models.Technology.id == new_possible[0]
        ).first()
        session.status = "guessed"
        session.possible_technologies = json.dumps(new_possible)
        session.answers = json.dumps(answers)
        db.commit()

        return {
            "session_id": session.id,
            "question": None,
            "question_description": None,
            "status": "guessed",
            "possible_count": len(new_possible),
            "result": schemas.Technology.from_orm(tech)
        }

    # Actualizar sesión con nueva pregunta
    session.current_question_id = next_question.id
    session.possible_technologies = json.dumps(new_possible)
    session.answers = json.dumps(answers)
    db.commit()

    return {
        "session_id": session.id,
        "question": next_question.question,
        "question_description": next_question.description,
        "status": "active",
        "possible_count": len(new_possible),
        "result": None
    }


@app.post("/game/confirm")
def confirm_guess(session_id: int, correct: bool, db: Session = Depends(get_db)):
    """Confirma si la adivinanza fue correcta"""
    session = db.query(models.GameSession).filter(
        models.GameSession.id == session_id
    ).first()

    if not session:
        raise HTTPException(status_code=404, detail="Sesión no encontrada")

    if correct:
        session.status = "won"
    else:
        session.status = "lost"

    db.commit()

    return {"status": session.status}


@app.get("/technologies", response_model=List[schemas.Technology])
def get_technologies(db: Session = Depends(get_db)):
    """Obtiene todas las tecnologías"""
    technologies = db.query(models.Technology).all()
    return technologies


@app.get("/technologies/{tech_id}/characteristics")
def get_technology_characteristics(tech_id: int, db: Session = Depends(get_db)):
    """
    Obtiene todas las características y respuestas de una tecnología específica.
    """
    tech = db.query(models.Technology).filter(models.Technology.id == tech_id).first()
    if not tech:
        raise HTTPException(status_code=404, detail="Tecnología no encontrada")

    # Obtener todas las características
    all_questions = db.query(models.Characteristic).all()

    characteristics = []
    for question in all_questions:
        stmt = models.technology_characteristics.select().where(
            (models.technology_characteristics.c.technology_id == tech_id) &
            (models.technology_characteristics.c.characteristic_id == question.id)
        )
        result = db.execute(stmt).fetchone()

        characteristics.append({
            "question_id": question.id,
            "question": question.question,
            "category": question.category,
            "description": question.description,
            "answer": "Sí" if result and result.value == True else
                     "No" if result and result.value == False else
                     "Sin información",
            "reason": result.reason if result else None
        })

    return {
        "technology": {
            "id": tech.id,
            "name": tech.name,
            "description": tech.description,
            "category": tech.category
        },
        "characteristics": characteristics
    }


@app.put("/technologies/{tech_id}/characteristics/{char_id}")
def update_technology_characteristic(
    tech_id: int,
    char_id: int,
    request: schemas.UpdateCharacteristicRequest,
    db: Session = Depends(get_db)
):
    """
    Actualiza la respuesta de una característica para una tecnología.

    - answer=True: Sí
    - answer=False: No
    """
    # Verificar que la tecnología existe
    tech = db.query(models.Technology).filter(models.Technology.id == tech_id).first()
    if not tech:
        raise HTTPException(status_code=404, detail="Tecnología no encontrada")

    # Verificar que la característica existe
    char = db.query(models.Characteristic).filter(models.Characteristic.id == char_id).first()
    if not char:
        raise HTTPException(status_code=404, detail="Característica no encontrada")

    # Buscar si ya existe la relación (siempre debería existir)
    stmt = models.technology_characteristics.select().where(
        (models.technology_characteristics.c.technology_id == tech_id) &
        (models.technology_characteristics.c.characteristic_id == char_id)
    )
    existing = db.execute(stmt).fetchone()

    answer = request.answer
    reason = request.reason

    if existing:
        # Actualizar
        update_stmt = models.technology_characteristics.update().where(
            (models.technology_characteristics.c.technology_id == tech_id) &
            (models.technology_characteristics.c.characteristic_id == char_id)
        ).values(value=answer, reason=reason)
        db.execute(update_stmt)
    else:
        # Insertar (solo si no existe, pero debería existir siempre)
        insert_stmt = models.technology_characteristics.insert().values(
            technology_id=tech_id,
            characteristic_id=char_id,
            value=answer,
            reason=reason
        )
        db.execute(insert_stmt)

    db.commit()
    return {
        "status": "updated",
        "answer": "Sí" if answer else "No",
        "reason": reason
    }


@app.get("/technologies/detailed")
def get_all_technologies_detailed(db: Session = Depends(get_db)):
    """
    Obtiene todas las tecnologías con un resumen de sus respuestas.
    """
    technologies = db.query(models.Technology).all()
    all_questions = db.query(models.Characteristic).all()

    result = []
    for tech in technologies:
        # Contar respuestas
        yes_count = 0
        no_count = 0
        unknown_count = 0

        for question in all_questions:
            stmt = models.technology_characteristics.select().where(
                (models.technology_characteristics.c.technology_id == tech.id) &
                (models.technology_characteristics.c.characteristic_id == question.id)
            )
            answer = db.execute(stmt).fetchone()

            if answer is None:
                unknown_count += 1
            elif answer.value == True:
                yes_count += 1
            else:
                no_count += 1

        result.append({
            "id": tech.id,
            "name": tech.name,
            "description": tech.description,
            "category": tech.category,
            "stats": {
                "total_questions": len(all_questions),
                "yes_count": yes_count,
                "no_count": no_count,
                "unknown_count": unknown_count,
                "coverage_percent": round((yes_count + no_count) / len(all_questions) * 100, 1)
            }
        })

    return {
        "total_technologies": len(technologies),
        "technologies": result
    }


@app.get("/statistics/questions")
def get_questions_statistics(db: Session = Depends(get_db)):
    """
    Obtiene estadísticas de todas las preguntas.

    Muestra para cada pregunta:
    - Cuántas tecnologías responden Sí/No/Sin información
    - Balance score (ideal: cercano a 1.0 = división 50/50)
    - Entropía (ideal: cercano a 1.0 = máxima información)
    - Porcentajes de distribución
    """
    # Obtener todas las tecnologías y preguntas
    all_technologies = db.query(models.Technology).all()
    tech_ids = [tech.id for tech in all_technologies]

    all_questions = db.query(models.Characteristic).all()

    statistics = []

    for question in all_questions:
        balance_info = calculate_question_balance(db, question.id, tech_ids)

        total = len(tech_ids)
        total_defined = balance_info["count_yes"] + balance_info["count_no"]
        coverage_ratio = total_defined / total if total > 0 else 0
        combined_score = balance_info["balance_score"] * coverage_ratio

        statistics.append({
            "question_id": question.id,
            "question": question.question,
            "category": question.category,
            "count_yes": balance_info["count_yes"],
            "count_no": balance_info["count_no"],
            "count_unknown": balance_info["count_unknown"],
            "percent_yes": round(balance_info["count_yes"] / total * 100, 1) if total > 0 else 0,
            "percent_no": round(balance_info["count_no"] / total * 100, 1) if total > 0 else 0,
            "percent_unknown": round(balance_info["count_unknown"] / total * 100, 1) if total > 0 else 0,
            "coverage": round(coverage_ratio * 100, 1),
            "balance_score": round(balance_info["balance_score"], 3),
            "entropy": round(balance_info["entropy"], 3),
            "combined_score": round(combined_score, 3),
            "quality": "Excelente" if combined_score >= 0.5 else
                       "Buena" if combined_score >= 0.3 else
                       "Regular" if combined_score >= 0.15 else
                       "Pobre"
        })

    # Ordenar por combined_score descendente (mejores preguntas primero)
    statistics.sort(key=lambda x: x["combined_score"], reverse=True)

    return {
        "total_technologies": len(tech_ids),
        "total_questions": len(all_questions),
        "statistics": statistics
    }


@app.get("/game/{session_id}/compare/{tech_id}")
def compare_user_answers(session_id: int, tech_id: int, db: Session = Depends(get_db)):
    """
    Compara las respuestas del usuario con las características de una tecnología específica.
    Útil para ver por qué el algoritmo adivinó o no correctamente.
    """
    # Obtener la sesión
    session = db.query(models.GameSession).filter(models.GameSession.id == session_id).first()
    if not session:
        raise HTTPException(status_code=404, detail="Sesión no encontrada")

    # Obtener la tecnología
    tech = db.query(models.Technology).filter(models.Technology.id == tech_id).first()
    if not tech:
        raise HTTPException(status_code=404, detail="Tecnología no encontrada")

    # Parsear las respuestas del usuario
    user_answers = json.loads(session.answers)

    # Preparar la comparación
    comparison = []
    matches = 0
    mismatches = 0
    skipped = 0

    for user_answer in user_answers:
        question_id = user_answer["question_id"]
        user_value = user_answer["answer"]  # True, False, o None

        # Obtener la pregunta
        question = db.query(models.Characteristic).filter(
            models.Characteristic.id == question_id
        ).first()

        if not question:
            continue

        # Obtener la respuesta de la tecnología
        stmt = models.technology_characteristics.select().where(
            (models.technology_characteristics.c.technology_id == tech_id) &
            (models.technology_characteristics.c.characteristic_id == question_id)
        )
        tech_answer = db.execute(stmt).fetchone()

        # Determinar el match
        if user_value is None:
            # Usuario respondió "No sé"
            match_status = "skipped"
            skipped += 1
        elif tech_answer and tech_answer.value == user_value:
            # Coincide
            match_status = "match"
            matches += 1
        else:
            # No coincide
            match_status = "mismatch"
            mismatches += 1

        comparison.append({
            "question": question.question,
            "user_answer": "Sí" if user_value == True else "No" if user_value == False else "No sé",
            "tech_answer": "Sí" if tech_answer and tech_answer.value else "No" if tech_answer else "Sin datos",
            "match": match_status,
            "reason": tech_answer.reason if tech_answer else None
        })

    # Calcular porcentaje de coincidencia
    total_answered = matches + mismatches
    match_percentage = round((matches / total_answered * 100) if total_answered > 0 else 0, 1)

    return {
        "session_id": session_id,
        "technology": {
            "id": tech.id,
            "name": tech.name,
            "description": tech.description,
            "category": tech.category
        },
        "summary": {
            "total_questions": len(user_answers),
            "matches": matches,
            "mismatches": mismatches,
            "skipped": skipped,
            "match_percentage": match_percentage
        },
        "comparison": comparison
    }
