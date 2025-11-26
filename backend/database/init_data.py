import sys
import os

# Añadir el directorio parent al path para poder importar app
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.models import Base, Technology, Characteristic, technology_characteristics
from app.database import engine, SessionLocal
from questions_data import QUESTIONS


def init_sample_data():
    """Inicializa la base de datos con datos de ejemplo"""
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()

    try:
        # Verificar si ya hay datos
        existing_tech = db.query(Technology).first()
        if existing_tech:
            print("La base de datos ya contiene datos. Saltando inicialización.")
            return

        # Crear tecnologías (expandido)
        technologies = [
            # Lenguajes de Programación
            Technology(name="Python", description="Lenguaje de programación versátil y fácil de aprender", category="lenguaje"),
            Technology(name="JavaScript", description="Lenguaje de programación para web", category="lenguaje"),
            Technology(name="Java", description="Lenguaje de programación orientado a objetos", category="lenguaje"),
            Technology(name="TypeScript", description="Superset de JavaScript con tipado estático", category="lenguaje"),
            Technology(name="Go", description="Lenguaje de programación concurrente de Google", category="lenguaje"),
            Technology(name="Rust", description="Lenguaje de programación seguro y concurrente", category="lenguaje"),
            Technology(name="PHP", description="Lenguaje de scripting para desarrollo web", category="lenguaje"),
            Technology(name="C#", description="Lenguaje de programación de Microsoft", category="lenguaje"),
            Technology(name="Ruby", description="Lenguaje de programación dinámico y expresivo", category="lenguaje"),

            # Frameworks Backend
            Technology(name="Django", description="Framework web de Python de alto nivel", category="framework"),
            Technology(name="FastAPI", description="Framework moderno y rápido para APIs con Python", category="framework"),
            Technology(name="Flask", description="Microframework web de Python", category="framework"),
            Technology(name="Spring", description="Framework empresarial de Java", category="framework"),
            Technology(name="Express.js", description="Framework minimalista de Node.js", category="framework"),
            Technology(name="Laravel", description="Framework PHP elegante y expresivo", category="framework"),
            Technology(name="CodeIgniter", description="Framework PHP ligero y rápido con MVC", category="framework"),
            Technology(name="Symfony", description="Framework PHP robusto y flexible para empresas", category="framework"),
            Technology(name="Ruby on Rails", description="Framework web de Ruby con convención sobre configuración", category="framework"),
            Technology(name=".NET Core", description="Framework multiplataforma de Microsoft", category="framework"),

            # Frameworks Frontend
            Technology(name="React", description="Biblioteca de JavaScript para construir interfaces de usuario", category="framework"),
            Technology(name="Vue.js", description="Framework progresivo de JavaScript", category="framework"),
            Technology(name="Angular", description="Framework de TypeScript de Google", category="framework"),
            Technology(name="Svelte", description="Framework que compila en tiempo de build", category="framework"),

            # Runtimes
            Technology(name="Node.js", description="Runtime de JavaScript en el servidor", category="runtime"),
            Technology(name="Deno", description="Runtime moderno y seguro para JavaScript/TypeScript", category="runtime"),

            # Bases de Datos
            Technology(name="PostgreSQL", description="Base de datos relacional avanzada", category="base_de_datos"),
            Technology(name="MongoDB", description="Base de datos NoSQL orientada a documentos", category="base_de_datos"),
            Technology(name="MySQL", description="Sistema de gestión de bases de datos relacional", category="base_de_datos"),
            Technology(name="Redis", description="Base de datos en memoria clave-valor", category="base_de_datos"),
            Technology(name="SQLite", description="Base de datos SQL embebida", category="base_de_datos"),

            # Herramientas DevOps
            Technology(name="Docker", description="Plataforma de contenedores", category="herramienta"),
            Technology(name="Kubernetes", description="Orquestador de contenedores", category="herramienta"),
            Technology(name="Git", description="Sistema de control de versiones", category="herramienta"),
            Technology(name="Jenkins", description="Servidor de automatización para CI/CD", category="herramienta"),

            # Gestores de Paquetes
            Technology(name="npm", description="Gestor de paquetes de Node.js", category="gestor_paquetes"),
            Technology(name="pip", description="Gestor de paquetes de Python", category="gestor_paquetes"),
            Technology(name="npx", description="Ejecutor de paquetes de npm sin instalación global", category="gestor_paquetes"),
            Technology(name="Composer", description="Gestor de dependencias para PHP", category="gestor_paquetes"),
        ]

        for tech in technologies:
            db.add(tech)
        db.commit()

        # Crear características (preguntas expandidas) desde archivo importado
        characteristics = [
            Characteristic(
                question=q["question"],
                category=q["category"],
                description=q["description"]
            ) for q in QUESTIONS
        ]

        for char in characteristics:
            db.add(char)
        db.commit()

        # Refrescar para obtener los IDs
        for tech in technologies:
            db.refresh(tech)
        for char in characteristics:
            db.refresh(char)

        # Crear relaciones (tecnología -> característica -> valor)
        relationships = [
            # ==================== PYTHON ====================
            ("Python", "¿Es un lenguaje de programación?", True),
            ("Python", "¿Se usa para desarrollo web?", False),
            ("Python", "¿Tiene tipado estático?", False),
            ("Python", "¿Es de código abierto?", True),
            ("Python", "¿Se ejecuta en el navegador?", False),
            ("Python", "¿Es un framework?", False),
            ("Python", "¿Se usa para backend?", True),
            ("Python", "¿Es una base de datos?", False),
            ("Python", "¿Requiere compilación?", False),
            ("Python", "¿Es una herramienta de DevOps?", False),
            ("Python", "¿Es un runtime o entorno de ejecución?", True),
            ("Python", "¿Es un gestor de paquetes?", False),
            ("Python", "¿Se usa en bancos o fintech?", True),
            ("Python", "¿Se usa en startups?", True),
            ("Python", "¿Se usa en empresas grandes (enterprise)?", True),
            ("Python", "¿Tiene tipado duck typing?", True),
            ("Python", "¿Tiene un gestor de paquetes propio?", True),
            ("Python", "¿Soporta múltiples paradigmas?", True),
            ("Python", "¿Es multiplataforma?", True),
            ("Python", "¿Tiene una comunidad activa?", True),
            ("Python", "¿Tiene alta demanda laboral?", True),
            ("Python", "¿Tiene garbage collector?", True),
            ("Python", "¿Tiene más de 20 años?", True),
            ("Python", "¿Soporta async/await nativo?", True),

            # ==================== JAVASCRIPT ====================
            ("JavaScript", "¿Es un lenguaje de programación?", True),
            ("JavaScript", "¿Se usa para desarrollo web?", True),
            ("JavaScript", "¿Tiene tipado estático?", False),
            ("JavaScript", "¿Es de código abierto?", True),
            ("JavaScript", "¿Se ejecuta en el navegador?", True),
            ("JavaScript", "¿Es un framework?", False),
            ("JavaScript", "¿Se usa para backend?", True),
            ("JavaScript", "¿Es una base de datos?", False),
            ("JavaScript", "¿Requiere compilación?", False),
            ("JavaScript", "¿Se usa en startups?", True),
            ("JavaScript", "¿Se usa en empresas grandes (enterprise)?", True),
            ("JavaScript", "¿Tiene tipado duck typing?", True),
            ("JavaScript", "¿Soporta múltiples paradigmas?", True),
            ("JavaScript", "¿Es multiplataforma?", True),
            ("JavaScript", "¿Tiene una comunidad activa?", True),
            ("JavaScript", "¿Tiene alta demanda laboral?", True),
            ("JavaScript", "¿Tiene garbage collector?", True),
            ("JavaScript", "¿Tiene más de 20 años?", True),
            ("JavaScript", "¿Soporta async/await nativo?", True),

            # ==================== JAVA ====================
            ("Java", "¿Es un lenguaje de programación?", True),
            ("Java", "¿Se usa para desarrollo web?", False),
            ("Java", "¿Tiene tipado estático?", True),
            ("Java", "¿Es de código abierto?", True),
            ("Java", "¿Se ejecuta en el navegador?", False),
            ("Java", "¿Es un framework?", False),
            ("Java", "¿Se usa para backend?", True),
            ("Java", "¿Es una base de datos?", False),
            ("Java", "¿Requiere compilación?", True),
            ("Java", "¿Se usa en bancos o fintech?", True),
            ("Java", "¿Se usa en empresas grandes (enterprise)?", True),
            ("Java", "¿Tiene certificaciones oficiales?", True),
            ("Java", "¿Usa JIT compilation?", True),
            ("Java", "¿Soporta múltiples paradigmas?", True),
            ("Java", "¿Es multiplataforma?", True),
            ("Java", "¿Tiene una comunidad activa?", True),
            ("Java", "¿Tiene alta demanda laboral?", True),
            ("Java", "¿Usa hilos o concurrencia?", True),
            ("Java", "¿Tiene garbage collector?", True),
            ("Java", "¿Tiene más de 20 años?", True),

            # ==================== TYPESCRIPT ====================
            ("TypeScript", "¿Es un lenguaje de programación?", True),
            ("TypeScript", "¿Se usa para desarrollo web?", True),
            ("TypeScript", "¿Tiene tipado estático?", True),
            ("TypeScript", "¿Es de código abierto?", True),
            ("TypeScript", "¿Se ejecuta en el navegador?", True),
            ("TypeScript", "¿Es un framework?", False),
            ("TypeScript", "¿Se usa para backend?", True),
            ("TypeScript", "¿Es una base de datos?", False),
            ("TypeScript", "¿Requiere compilación?", True),
            ("TypeScript", "¿Se usa en startups?", True),
            ("TypeScript", "¿Se usa en empresas grandes (enterprise)?", True),
            ("TypeScript", "¿Es multiplataforma?", True),
            ("TypeScript", "¿Tiene una comunidad activa?", True),
            ("TypeScript", "¿Es mantenido por una gran empresa?", True),
            ("TypeScript", "¿Tiene alta demanda laboral?", True),
            ("TypeScript", "¿Se originó en Microsoft?", True),

            # ==================== GO ====================
            ("Go", "¿Es un lenguaje de programación?", True),
            ("Go", "¿Se usa para desarrollo web?", False),
            ("Go", "¿Tiene tipado estático?", True),
            ("Go", "¿Es de código abierto?", True),
            ("Go", "¿Se ejecuta en el navegador?", False),
            ("Go", "¿Es un framework?", False),
            ("Go", "¿Se usa para backend?", True),
            ("Go", "¿Requiere compilación?", True),
            ("Go", "¿Se usa en startups?", True),
            ("Go", "¿Se usa en empresas grandes (enterprise)?", True),
            ("Go", "¿Es multiplataforma?", True),
            ("Go", "¿Tiene una comunidad activa?", True),
            ("Go", "¿Es mantenido por una gran empresa?", True),
            ("Go", "¿Tiene alto rendimiento?", True),
            ("Go", "¿Usa hilos o concurrencia?", True),
            ("Go", "¿Tiene garbage collector?", True),
            ("Go", "¿Fue creado por Google?", True),

            # ==================== RUST ====================
            ("Rust", "¿Es un lenguaje de programación?", True),
            ("Rust", "¿Se usa para desarrollo web?", False),
            ("Rust", "¿Tiene tipado estático?", True),
            ("Rust", "¿Es de código abierto?", True),
            ("Rust", "¿Se ejecuta en el navegador?", False),
            ("Rust", "¿Es un framework?", False),
            ("Rust", "¿Se usa para backend?", True),
            ("Rust", "¿Requiere compilación?", True),
            ("Rust", "¿Se usa en startups?", True),
            ("Rust", "¿Es multiplataforma?", True),
            ("Rust", "¿Tiene una comunidad activa?", True),
            ("Rust", "¿Tiene alto rendimiento?", True),
            ("Rust", "¿Usa hilos o concurrencia?", True),
            ("Rust", "¿Tiene garbage collector?", False),

            # ==================== PHP ====================
            ("PHP", "¿Es un lenguaje de programación?", True),
            ("PHP", "¿Se usa para desarrollo web?", True),
            ("PHP", "¿Tiene tipado estático?", False),
            ("PHP", "¿Es de código abierto?", True),
            ("PHP", "¿Se ejecuta en el navegador?", False),
            ("PHP", "¿Es un framework?", False),
            ("PHP", "¿Se usa para backend?", True),
            ("PHP", "¿Requiere compilación?", False),
            ("PHP", "¿Se usa en empresas grandes (enterprise)?", True),
            ("PHP", "¿Es multiplataforma?", True),
            ("PHP", "¿Tiene una comunidad activa?", True),
            ("PHP", "¿Tiene alta demanda laboral?", True),
            ("PHP", "¿Tiene más de 20 años?", True),

            # ==================== C# ====================
            ("C#", "¿Es un lenguaje de programación?", True),
            ("C#", "¿Se usa para desarrollo web?", False),
            ("C#", "¿Tiene tipado estático?", True),
            ("C#", "¿Es de código abierto?", True),
            ("C#", "¿Se ejecuta en el navegador?", False),
            ("C#", "¿Es un framework?", False),
            ("C#", "¿Se usa para backend?", True),
            ("C#", "¿Requiere compilación?", True),
            ("C#", "¿Se usa en empresas grandes (enterprise)?", True),
            ("C#", "¿Tiene certificaciones oficiales?", True),
            ("C#", "¿Es multiplataforma?", True),
            ("C#", "¿Tiene una comunidad activa?", True),
            ("C#", "¿Es mantenido por una gran empresa?", True),
            ("C#", "¿Tiene alta demanda laboral?", True),
            ("C#", "¿Tiene garbage collector?", True),
            ("C#", "¿Se originó en Microsoft?", True),

            # ==================== DJANGO ====================
            ("Django", "¿Es un lenguaje de programación?", False),
            ("Django", "¿Se usa para desarrollo web?", True),
            ("Django", "¿Es de código abierto?", True),
            ("Django", "¿Se ejecuta en el navegador?", False),
            ("Django", "¿Es un framework?", True),
            ("Django", "¿Se usa para backend?", True),
            ("Django", "¿Es una base de datos?", False),
            ("Django", "¿Tiene un ORM integrado?", True),
            ("Django", "¿Sigue el patrón MVC?", True),
            ("Django", "¿Se usa en startups?", True),
            ("Django", "¿Se usa en empresas grandes (enterprise)?", True),
            ("Django", "¿Tiene una comunidad activa?", True),
            ("Django", "¿Tiene alta demanda laboral?", True),
            ("Django", "¿Tiene admin panel integrado?", True),

            # ==================== FASTAPI ====================
            ("FastAPI", "¿Es un lenguaje de programación?", False),
            ("FastAPI", "¿Se usa para desarrollo web?", True),
            ("FastAPI", "¿Es de código abierto?", True),
            ("FastAPI", "¿Se ejecuta en el navegador?", False),
            ("FastAPI", "¿Es un framework?", True),
            ("FastAPI", "¿Se usa para backend?", True),
            ("FastAPI", "¿Es una base de datos?", False),
            ("FastAPI", "¿Se usa en startups?", True),
            ("FastAPI", "¿Tiene una comunidad activa?", True),
            ("FastAPI", "¿Tiene alto rendimiento?", True),
            ("FastAPI", "¿Soporta async/await nativo?", True),

            # ==================== FLASK ====================
            ("Flask", "¿Es un lenguaje de programación?", False),
            ("Flask", "¿Se usa para desarrollo web?", True),
            ("Flask", "¿Es de código abierto?", True),
            ("Flask", "¿Se ejecuta en el navegador?", False),
            ("Flask", "¿Es un framework?", True),
            ("Flask", "¿Se usa para backend?", True),
            ("Flask", "¿Tiene un ORM integrado?", False),
            ("Flask", "¿Se usa en startups?", True),
            ("Flask", "¿Tiene una comunidad activa?", True),

            # ==================== SPRING ====================
            ("Spring", "¿Es un lenguaje de programación?", False),
            ("Spring", "¿Se usa para desarrollo web?", True),
            ("Spring", "¿Es de código abierto?", True),
            ("Spring", "¿Se ejecuta en el navegador?", False),
            ("Spring", "¿Es un framework?", True),
            ("Spring", "¿Se usa para backend?", True),
            ("Spring", "¿Tiene un ORM integrado?", True),
            ("Spring", "¿Sigue el patrón MVC?", True),
            ("Spring", "¿Se usa en bancos o fintech?", True),
            ("Spring", "¿Se usa en empresas grandes (enterprise)?", True),
            ("Spring", "¿Tiene certificaciones oficiales?", True),
            ("Spring", "¿Tiene una comunidad activa?", True),
            ("Spring", "¿Tiene alta demanda laboral?", True),

            # ==================== EXPRESS.JS ====================
            ("Express.js", "¿Es un lenguaje de programación?", False),
            ("Express.js", "¿Se usa para desarrollo web?", True),
            ("Express.js", "¿Es de código abierto?", True),
            ("Express.js", "¿Se ejecuta en el navegador?", False),
            ("Express.js", "¿Es un framework?", True),
            ("Express.js", "¿Se usa para backend?", True),
            ("Express.js", "¿Tiene un ORM integrado?", False),
            ("Express.js", "¿Se usa en startups?", True),
            ("Express.js", "¿Tiene una comunidad activa?", True),
            ("Express.js", "¿Tiene alta demanda laboral?", True),

            # ==================== LARAVEL ====================
            ("Laravel", "¿Es un lenguaje de programación?", False),
            ("Laravel", "¿Se usa para desarrollo web?", True),
            ("Laravel", "¿Es de código abierto?", True),
            ("Laravel", "¿Se ejecuta en el navegador?", False),
            ("Laravel", "¿Es un framework?", True),
            ("Laravel", "¿Se usa para backend?", True),
            ("Laravel", "¿Tiene un ORM integrado?", True),
            ("Laravel", "¿Sigue el patrón MVC?", True),
            ("Laravel", "¿Se usa en startups?", True),
            ("Laravel", "¿Tiene una comunidad activa?", True),
            ("Laravel", "¿Tiene alta demanda laboral?", True),

            # ==================== .NET CORE ====================
            (".NET Core", "¿Es un lenguaje de programación?", False),
            (".NET Core", "¿Se usa para desarrollo web?", True),
            (".NET Core", "¿Es de código abierto?", True),
            (".NET Core", "¿Se ejecuta en el navegador?", False),
            (".NET Core", "¿Es un framework?", True),
            (".NET Core", "¿Se usa para backend?", True),
            (".NET Core", "¿Tiene un ORM integrado?", True),
            (".NET Core", "¿Sigue el patrón MVC?", True),
            (".NET Core", "¿Se usa en empresas grandes (enterprise)?", True),
            (".NET Core", "¿Tiene certificaciones oficiales?", True),
            (".NET Core", "¿Es multiplataforma?", True),
            (".NET Core", "¿Tiene una comunidad activa?", True),
            (".NET Core", "¿Es mantenido por una gran empresa?", True),
            (".NET Core", "¿Tiene alta demanda laboral?", True),
            (".NET Core", "¿Se originó en Microsoft?", True),

            # ==================== REACT ====================
            ("React", "¿Es un lenguaje de programación?", False),
            ("React", "¿Se usa para desarrollo web?", True),
            ("React", "¿Es de código abierto?", True),
            ("React", "¿Se ejecuta en el navegador?", True),
            ("React", "¿Es un framework?", True),
            ("React", "¿Se usa para backend?", False),
            ("React", "¿Es una base de datos?", False),
            ("React", "¿Se usa en startups?", True),
            ("React", "¿Se usa en empresas grandes (enterprise)?", True),
            ("React", "¿Usa virtual DOM?", True),
            ("React", "¿Tiene sistema de hooks?", True),
            ("React", "¿Tiene una comunidad activa?", True),
            ("React", "¿Es mantenido por una gran empresa?", True),
            ("React", "¿Tiene alta demanda laboral?", True),
            ("React", "¿Usa JSX?", True),

            # ==================== VUE.JS ====================
            ("Vue.js", "¿Es un lenguaje de programación?", False),
            ("Vue.js", "¿Se usa para desarrollo web?", True),
            ("Vue.js", "¿Es de código abierto?", True),
            ("Vue.js", "¿Se ejecuta en el navegador?", True),
            ("Vue.js", "¿Es un framework?", True),
            ("Vue.js", "¿Se usa para backend?", False),
            ("Vue.js", "¿Es una base de datos?", False),
            ("Vue.js", "¿Se usa en startups?", True),
            ("Vue.js", "¿Se usa en empresas grandes (enterprise)?", True),
            ("Vue.js", "¿Usa virtual DOM?", True),
            ("Vue.js", "¿Tiene sistema de hooks?", True),
            ("Vue.js", "¿Tiene una comunidad activa?", True),
            ("Vue.js", "¿Tiene alta demanda laboral?", True),
            ("Vue.js", "¿Tiene two-way data binding?", True),

            # ==================== ANGULAR ====================
            ("Angular", "¿Es un lenguaje de programación?", False),
            ("Angular", "¿Se usa para desarrollo web?", True),
            ("Angular", "¿Es de código abierto?", True),
            ("Angular", "¿Se ejecuta en el navegador?", True),
            ("Angular", "¿Es un framework?", True),
            ("Angular", "¿Se usa para backend?", False),
            ("Angular", "¿Se usa en empresas grandes (enterprise)?", True),
            ("Angular", "¿Sigue el patrón MVC?", True),
            ("Angular", "¿Tiene una comunidad activa?", True),
            ("Angular", "¿Es mantenido por una gran empresa?", True),
            ("Angular", "¿Tiene alta demanda laboral?", True),
            ("Angular", "¿Fue creado por Google?", True),
            ("Angular", "¿Tiene two-way data binding?", True),

            # ==================== SVELTE ====================
            ("Svelte", "¿Es un lenguaje de programación?", False),
            ("Svelte", "¿Se usa para desarrollo web?", True),
            ("Svelte", "¿Es de código abierto?", True),
            ("Svelte", "¿Se ejecuta en el navegador?", True),
            ("Svelte", "¿Es un framework?", True),
            ("Svelte", "¿Se usa para backend?", False),
            ("Svelte", "¿Requiere compilación?", True),
            ("Svelte", "¿Se usa en startups?", True),
            ("Svelte", "¿Tiene una comunidad activa?", True),
            ("Svelte", "¿Usa virtual DOM?", False),

            # ==================== NODE.JS ====================
            ("Node.js", "¿Es un lenguaje de programación?", False),
            ("Node.js", "¿Se usa para desarrollo web?", True),
            ("Node.js", "¿Es de código abierto?", True),
            ("Node.js", "¿Se ejecuta en el navegador?", False),
            ("Node.js", "¿Es un framework?", False),
            ("Node.js", "¿Se usa para backend?", True),
            ("Node.js", "¿Es un runtime o entorno de ejecución?", True),
            ("Node.js", "¿Se usa en startups?", True),
            ("Node.js", "¿Se usa en empresas grandes (enterprise)?", True),
            ("Node.js", "¿Tiene un gestor de paquetes propio?", True),
            ("Node.js", "¿Tiene LTS (Long Term Support)?", True),
            ("Node.js", "¿Es multiplataforma?", True),
            ("Node.js", "¿Tiene una comunidad activa?", True),
            ("Node.js", "¿Tiene alta demanda laboral?", True),
            ("Node.js", "¿Soporta async/await nativo?", True),

            # ==================== DENO ====================
            ("Deno", "¿Es un lenguaje de programación?", False),
            ("Deno", "¿Se usa para desarrollo web?", True),
            ("Deno", "¿Es de código abierto?", True),
            ("Deno", "¿Se ejecuta en el navegador?", False),
            ("Deno", "¿Es un framework?", False),
            ("Deno", "¿Se usa para backend?", True),
            ("Deno", "¿Es un runtime o entorno de ejecución?", True),
            ("Deno", "¿Se usa en startups?", True),
            ("Deno", "¿Es multiplataforma?", True),
            ("Deno", "¿Soporta async/await nativo?", True),

            # ==================== POSTGRESQL ====================
            ("PostgreSQL", "¿Es un lenguaje de programación?", False),
            ("PostgreSQL", "¿Es de código abierto?", True),
            ("PostgreSQL", "¿Es un framework?", False),
            ("PostgreSQL", "¿Se usa para backend?", True),
            ("PostgreSQL", "¿Es una base de datos?", True),
            ("PostgreSQL", "¿Es NoSQL?", False),
            ("PostgreSQL", "¿Se usa en bancos o fintech?", True),
            ("PostgreSQL", "¿Se usa en empresas grandes (enterprise)?", True),
            ("PostgreSQL", "¿Tiene una comunidad activa?", True),
            ("PostgreSQL", "¿Es relacional?", True),
            ("PostgreSQL", "¿Soporta transacciones ACID?", True),
            ("PostgreSQL", "¿Es en memoria (in-memory)?", False),

            # ==================== MONGODB ====================
            ("MongoDB", "¿Es un lenguaje de programación?", False),
            ("MongoDB", "¿Es de código abierto?", True),
            ("MongoDB", "¿Es un framework?", False),
            ("MongoDB", "¿Se usa para backend?", True),
            ("MongoDB", "¿Es una base de datos?", True),
            ("MongoDB", "¿Es NoSQL?", True),
            ("MongoDB", "¿Se usa en startups?", True),
            ("MongoDB", "¿Se usa en empresas grandes (enterprise)?", True),
            ("MongoDB", "¿Tiene una comunidad activa?", True),
            ("MongoDB", "¿Es relacional?", False),
            ("MongoDB", "¿Soporta transacciones ACID?", True),
            ("MongoDB", "¿Es en memoria (in-memory)?", False),

            # ==================== MYSQL ====================
            ("MySQL", "¿Es un lenguaje de programación?", False),
            ("MySQL", "¿Es de código abierto?", True),
            ("MySQL", "¿Es un framework?", False),
            ("MySQL", "¿Se usa para backend?", True),
            ("MySQL", "¿Es una base de datos?", True),
            ("MySQL", "¿Es NoSQL?", False),
            ("MySQL", "¿Se usa en empresas grandes (enterprise)?", True),
            ("MySQL", "¿Tiene una comunidad activa?", True),
            ("MySQL", "¿Tiene alta demanda laboral?", True),
            ("MySQL", "¿Es relacional?", True),
            ("MySQL", "¿Soporta transacciones ACID?", True),
            ("MySQL", "¿Es en memoria (in-memory)?", False),
            ("MySQL", "¿Tiene más de 20 años?", True),

            # ==================== REDIS ====================
            ("Redis", "¿Es un lenguaje de programación?", False),
            ("Redis", "¿Es de código abierto?", True),
            ("Redis", "¿Es un framework?", False),
            ("Redis", "¿Se usa para backend?", True),
            ("Redis", "¿Es una base de datos?", True),
            ("Redis", "¿Es NoSQL?", True),
            ("Redis", "¿Se usa en startups?", True),
            ("Redis", "¿Se usa en empresas grandes (enterprise)?", True),
            ("Redis", "¿Tiene una comunidad activa?", True),
            ("Redis", "¿Tiene alto rendimiento?", True),
            ("Redis", "¿Es relacional?", False),
            ("Redis", "¿Es en memoria (in-memory)?", True),

            # ==================== SQLITE ====================
            ("SQLite", "¿Es un lenguaje de programación?", False),
            ("SQLite", "¿Es de código abierto?", True),
            ("SQLite", "¿Es un framework?", False),
            ("SQLite", "¿Se usa para backend?", True),
            ("SQLite", "¿Es una base de datos?", True),
            ("SQLite", "¿Es NoSQL?", False),
            ("SQLite", "¿Se usa en startups?", True),
            ("SQLite", "¿Tiene una comunidad activa?", True),
            ("SQLite", "¿Es relacional?", True),
            ("SQLite", "¿Soporta transacciones ACID?", True),

            # ==================== DOCKER ====================
            ("Docker", "¿Es un lenguaje de programación?", False),
            ("Docker", "¿Es de código abierto?", True),
            ("Docker", "¿Se ejecuta en el navegador?", False),
            ("Docker", "¿Es un framework?", False),
            ("Docker", "¿Es una base de datos?", False),
            ("Docker", "¿Es una herramienta de DevOps?", True),
            ("Docker", "¿Se usa para contenedores?", True),
            ("Docker", "¿Se usa en startups?", True),
            ("Docker", "¿Se usa en empresas grandes (enterprise)?", True),
            ("Docker", "¿Tiene una comunidad activa?", True),
            ("Docker", "¿Tiene alta demanda laboral?", True),

            # ==================== KUBERNETES ====================
            ("Kubernetes", "¿Es un lenguaje de programación?", False),
            ("Kubernetes", "¿Es de código abierto?", True),
            ("Kubernetes", "¿Se ejecuta en el navegador?", False),
            ("Kubernetes", "¿Es un framework?", False),
            ("Kubernetes", "¿Es una base de datos?", False),
            ("Kubernetes", "¿Es una herramienta de DevOps?", True),
            ("Kubernetes", "¿Se usa para contenedores?", True),
            ("Kubernetes", "¿Se usa en empresas grandes (enterprise)?", True),
            ("Kubernetes", "¿Tiene una comunidad activa?", True),
            ("Kubernetes", "¿Es mantenido por una gran empresa?", True),
            ("Kubernetes", "¿Tiene alta demanda laboral?", True),
            ("Kubernetes", "¿Fue creado por Google?", True),

            # ==================== GIT ====================
            ("Git", "¿Es un lenguaje de programación?", False),
            ("Git", "¿Es de código abierto?", True),
            ("Git", "¿Se ejecuta en el navegador?", False),
            ("Git", "¿Es un framework?", False),
            ("Git", "¿Es una base de datos?", False),
            ("Git", "¿Es una herramienta de DevOps?", True),
            ("Git", "¿Se usa para contenedores?", False),
            ("Git", "¿Es un sistema de control de versiones?", True),
            ("Git", "¿Se usa en empresas grandes (enterprise)?", True),
            ("Git", "¿Tiene una comunidad activa?", True),
            ("Git", "¿Tiene alta demanda laboral?", True),

            # ==================== JENKINS ====================
            ("Jenkins", "¿Es un lenguaje de programación?", False),
            ("Jenkins", "¿Es de código abierto?", True),
            ("Jenkins", "¿Es un framework?", False),
            ("Jenkins", "¿Es una herramienta de DevOps?", True),
            ("Jenkins", "¿Se usa en empresas grandes (enterprise)?", True),
            ("Jenkins", "¿Tiene una comunidad activa?", True),
            ("Jenkins", "¿Tiene alta demanda laboral?", True),

            # ==================== NPM ====================
            ("npm", "¿Es un lenguaje de programación?", False),
            ("npm", "¿Es de código abierto?", True),
            ("npm", "¿Es un framework?", False),
            ("npm", "¿Es un gestor de paquetes?", True),
            ("npm", "¿Tiene una comunidad activa?", True),

            # ==================== PIP ====================
            ("pip", "¿Es un lenguaje de programación?", False),
            ("pip", "¿Es de código abierto?", True),
            ("pip", "¿Es un framework?", False),
            ("pip", "¿Es un gestor de paquetes?", True),
            ("pip", "¿Tiene una comunidad activa?", True),

            # ==================== NPX ====================
            ("npx", "¿Es un lenguaje de programación?", False),
            ("npx", "¿Es de código abierto?", True),
            ("npx", "¿Es un framework?", False),
            ("npx", "¿Es un gestor de paquetes?", True),
            ("npx", "¿Tiene una comunidad activa?", True),
            ("npx", "¿Es multiplataforma?", True),
            ("npx", "¿Tiene alta demanda laboral?", True),
            ("npx", "¿Fue creado en los 2010s?", True),

            # ==================== COMPOSER ====================
            ("Composer", "¿Es un lenguaje de programación?", False),
            ("Composer", "¿Es de código abierto?", True),
            ("Composer", "¿Es un framework?", False),
            ("Composer", "¿Es un gestor de paquetes?", True),
            ("Composer", "¿Tiene una comunidad activa?", True),
            ("Composer", "¿Es multiplataforma?", True),
            ("Composer", "¿Tiene alta demanda laboral?", True),
            ("Composer", "¿Fue creado en los 2010s?", True),

            # ==================== RELACIONES ADICIONALES PARA NUEVAS PREGUNTAS ====================

            # Python - Características Técnicas Adicionales
            ("Python", "¿Soporta programación funcional?", True),
            ("Python", "¿Soporta programación orientada a objetos?", True),
            ("Python", "¿Tiene inferencia de tipos?", True),
            ("Python", "¿Tiene manejo de excepciones?", True),
            ("Python", "¿Soporta metaprogramación?", True),
            ("Python", "¿Soporta decoradores/anotaciones?", True),
            ("Python", "¿Tiene string interpolation?", True),
            ("Python", "¿Usa list comprehensions?", True),
            ("Python", "¿Se usa en machine learning?", True),
            ("Python", "¿Se usa en data science?", True),
            ("Python", "¿Tiene un REPL?", True),
            ("Python", "¿Tiene formateador de código oficial?", True),
            ("Python", "¿Tiene linter oficial?", True),
            ("Python", "¿Tiene RFC process?", True),
            ("Python", "¿Organiza conferencias anuales?", True),
            ("Python", "¿Es interpreted en tiempo de ejecución?", True),
            ("Python", "¿Fue creado en los 90s?", True),

            # JavaScript - Características Técnicas Adicionales
            ("JavaScript", "¿Soporta programación funcional?", True),
            ("JavaScript", "¿Soporta programación orientada a objetos?", True),
            ("JavaScript", "¿Tiene manejo de excepciones?", True),
            ("JavaScript", "¿Usa prototipos en lugar de clases?", True),
            ("JavaScript", "¿Tiene string interpolation?", True),
            ("JavaScript", "¿Se usa en mobile development?", True),
            ("JavaScript", "¿Se usa en IoT?", True),
            ("JavaScript", "¿Tiene un REPL?", True),
            ("JavaScript", "¿Requiere build system?", False),
            ("JavaScript", "¿Tiene formateador de código oficial?", True),
            ("JavaScript", "¿Organiza conferencias anuales?", True),
            ("JavaScript", "¿Es interpreted en tiempo de ejecución?", True),
            ("JavaScript", "¿Fue creado en los 90s?", True),
            ("JavaScript", "¿Compila a bytecode?", False),

            # Java - Características Técnicas Adicionales
            ("Java", "¿Soporta programación funcional?", True),
            ("Java", "¿Soporta programación orientada a objetos?", True),
            ("Java", "¿Tiene manejo de excepciones?", True),
            ("Java", "¿Tiene generics o plantillas?", True),
            ("Java", "¿Soporta decoradores/anotaciones?", True),
            ("Java", "¿Soporta múltiple herencia?", False),
            ("Java", "¿Usa interfaces?", True),
            ("Java", "¿Tiene string interpolation?", False),
            ("Java", "¿Tiene un REPL?", True),
            ("Java", "¿Requiere build system?", True),
            ("Java", "¿Tiene formateador de código oficial?", False),
            ("Java", "¿Organiza conferencias anuales?", True),
            ("Java", "¿Compila a código nativo?", False),
            ("Java", "¿Compila a bytecode?", True),
            ("Java", "¿Fue creado en los 90s?", True),

            # TypeScript - Características Técnicas Adicionales
            ("TypeScript", "¿Soporta programación funcional?", True),
            ("TypeScript", "¿Soporta programación orientada a objetos?", True),
            ("TypeScript", "¿Tiene inferencia de tipos?", True),
            ("TypeScript", "¿Tiene generics o plantillas?", True),
            ("TypeScript", "¿Soporta decoradores/anotaciones?", True),
            ("TypeScript", "¿Usa interfaces?", True),
            ("TypeScript", "¿Tiene string interpolation?", True),
            ("TypeScript", "¿Compila a JavaScript?", True),
            ("TypeScript", "¿Fue creado en los 2010s?", True),

            # Go - Características Técnicas Adicionales
            ("Go", "¿Soporta programación funcional?", True),
            ("Go", "¿Tiene inferencia de tipos?", True),
            ("Go", "¿Tiene manejo de excepciones?", False),
            ("Go", "¿Usa interfaces?", True),
            ("Go", "¿Tiene string interpolation?", False),
            ("Go", "¿Tiene un REPL?", False),
            ("Go", "¿Requiere build system?", True),
            ("Go", "¿Tiene formateador de código oficial?", True),
            ("Go", "¿Compila a código nativo?", True),
            ("Go", "¿Se usa en cloud computing?", True),
            ("Go", "¿Es común en DevOps culture?", True),
            ("Go", "¿Fue creado en los 2000s?", True),

            # Rust - Características Técnicas Adicionales
            ("Rust", "¿Soporta programación funcional?", True),
            ("Rust", "¿Soporta programación orientada a objetos?", True),
            ("Rust", "¿Tiene inferencia de tipos?", True),
            ("Rust", "¿Tiene generics o plantillas?", True),
            ("Rust", "¿Usa memoria manual?", True),
            ("Rust", "¿Tiene pattern matching?", True),
            ("Rust", "¿Tiene system de macros?", True),
            ("Rust", "¿Tiene null safety?", True),
            ("Rust", "¿Usa interfaces?", True),
            ("Rust", "¿Compila a código nativo?", True),
            ("Rust", "¿Fue creado en los 2010s?", True),

            # PHP - Características Técnicas Adicionales
            ("PHP", "¿Soporta programación funcional?", True),
            ("PHP", "¿Soporta programación orientada a objetos?", True),
            ("PHP", "¿Tiene manejo de excepciones?", True),
            ("PHP", "¿Tiene string interpolation?", True),
            ("PHP", "¿Tiene un REPL?", True),
            ("PHP", "¿Es interpreted en tiempo de ejecución?", True),
            ("PHP", "¿Fue creado en los 90s?", True),

            # C# - Características Técnicas Adicionales
            ("C#", "¿Soporta programación funcional?", True),
            ("C#", "¿Soporta programación orientada a objetos?", True),
            ("C#", "¿Tiene inferencia de tipos?", True),
            ("C#", "¿Tiene manejo de excepciones?", True),
            ("C#", "¿Tiene generics o plantillas?", True),
            ("C#", "¿Soporta decoradores/anotaciones?", True),
            ("C#", "¿Usa interfaces?", True),
            ("C#", "¿Soporta extension methods?", True),
            ("C#", "¿Tiene string interpolation?", True),
            ("C#", "¿Compila a bytecode?", True),
            ("C#", "¿Fue creado en los 2000s?", True),
            ("C#", "¿Se usa en desarrollo de juegos?", True),

            # React - Características Técnicas Adicionales
            ("React", "¿Requiere build system?", True),
            ("React", "¿Soporta hot reload?", True),
            ("React", "¿Fue creado en los 2010s?", True),

            # Vue.js - Características Técnicas Adicionales
            ("Vue.js", "¿Requiere build system?", True),
            ("Vue.js", "¿Soporta hot reload?", True),
            ("Vue.js", "¿Fue creado en los 2010s?", True),

            # Angular - Características Técnicas Adicionales
            ("Angular", "¿Requiere build system?", True),
            ("Angular", "¿Soporta hot reload?", True),
            ("Angular", "¿Tiene dependency injection?", True),
            ("Angular", "¿Fue creado en los 2010s?", True),

            # Node.js - Características Técnicas Adicionales
            ("Node.js", "¿Soporta multithreading nativo?", False),
            ("Node.js", "¿Tiene un REPL?", True),
            ("Node.js", "¿Se usa en cloud computing?", True),
            ("Node.js", "¿Es común en DevOps culture?", True),
            ("Node.js", "¿Fue creado en los 2000s?", True),

            # Django - Características Técnicas Adicionales
            ("Django", "¿Requiere build system?", False),
            ("Django", "¿Soporta hot reload?", True),
            ("Django", "¿Organiza conferencias anuales?", True),
            ("Django", "¿Fue creado en los 2000s?", True),

            # FastAPI - Características Técnicas Adicionales
            ("FastAPI", "¿Requiere build system?", False),
            ("FastAPI", "¿Fue creado en los 2010s?", True),

            # PostgreSQL - Características Técnicas Adicionales
            ("PostgreSQL", "¿Soporta foreign keys?", True),
            ("PostgreSQL", "¿Tiene stored procedures?", True),
            ("PostgreSQL", "¿Soporta full-text search?", True),
            ("PostgreSQL", "¿Organiza conferencias anuales?", True),
            ("PostgreSQL", "¿Fue creado en los 90s?", True),

            # MongoDB - Características Técnicas Adicionales
            ("MongoDB", "¿Soporta foreign keys?", False),
            ("MongoDB", "¿Tiene stored procedures?", False),
            ("MongoDB", "¿Soporta full-text search?", True),
            ("MongoDB", "¿Fue creado en los 2000s?", True),

            # Redis - Características Técnicas Adicionales
            ("Redis", "¿Soporta foreign keys?", False),
            ("Redis", "¿Fue creado en los 2000s?", True),

            # Docker - Características Técnicas Adicionales
            ("Docker", "¿Es común en DevOps culture?", True),
            ("Docker", "¿Se usa en cloud computing?", True),
            ("Docker", "¿Soporta CI/CD pipelines?", True),
            ("Docker", "¿Fue creado en los 2010s?", True),

            # Kubernetes - Características Técnicas Adicionales
            ("Kubernetes", "¿Es infrastructure as code?", True),
            ("Kubernetes", "¿Soporta CI/CD pipelines?", True),
            ("Kubernetes", "¿Tiene service discovery?", True),
            ("Kubernetes", "¿Se usa en cloud computing?", True),
            ("Kubernetes", "¿Fue creado en los 2010s?", True),

            # Git - Características Técnicas Adicionales
            ("Git", "¿Es común en DevOps culture?", True),
            ("Git", "¿Organiza conferencias anuales?", True),
            ("Git", "¿Fue creado en los 2000s?", True),

            # ==================== RUBY ====================
            ("Ruby", "¿Es un lenguaje de programación?", True),
            ("Ruby", "¿Se usa para desarrollo web?", True),
            ("Ruby", "¿Tiene tipado estático?", False),
            ("Ruby", "¿Es de código abierto?", True),
            ("Ruby", "¿Se ejecuta en el navegador?", False),
            ("Ruby", "¿Es un framework?", False),
            ("Ruby", "¿Se usa para backend?", True),
            ("Ruby", "¿Requiere compilación?", False),
            ("Ruby", "¿Se usa en startups?", True),
            ("Ruby", "¿Se usa en empresas grandes (enterprise)?", True),
            ("Ruby", "¿Es multiplataforma?", True),
            ("Ruby", "¿Tiene una comunidad activa?", True),
            ("Ruby", "¿Tiene alta demanda laboral?", True),
            ("Ruby", "¿Soporta programación funcional?", True),
            ("Ruby", "¿Soporta programación orientada a objetos?", True),
            ("Ruby", "¿Tiene inferencia de tipos?", False),
            ("Ruby", "¿Tiene manejo de excepciones?", True),
            ("Ruby", "¿Soporta metaprogramación?", True),
            ("Ruby", "¿Tiene string interpolation?", True),
            ("Ruby", "¿Tiene un REPL?", True),
            ("Ruby", "¿Es interpreted en tiempo de ejecución?", True),
            ("Ruby", "¿Fue creado en los 90s?", True),
            ("Ruby", "¿Tiene garbage collector?", True),

            # ==================== CODEIGNITER ====================
            ("CodeIgniter", "¿Es un lenguaje de programación?", False),
            ("CodeIgniter", "¿Se usa para desarrollo web?", True),
            ("CodeIgniter", "¿Es de código abierto?", True),
            ("CodeIgniter", "¿Se ejecuta en el navegador?", False),
            ("CodeIgniter", "¿Es un framework?", True),
            ("CodeIgniter", "¿Se usa para backend?", True),
            ("CodeIgniter", "¿Es una base de datos?", False),
            ("CodeIgniter", "¿Sigue el patrón MVC?", True),
            ("CodeIgniter", "¿Tiene un ORM integrado?", False),
            ("CodeIgniter", "¿Se usa en startups?", True),
            ("CodeIgniter", "¿Se usa en empresas grandes (enterprise)?", True),
            ("CodeIgniter", "¿Tiene una comunidad activa?", True),
            ("CodeIgniter", "¿Tiene alta demanda laboral?", True),
            ("CodeIgniter", "¿Requiere build system?", False),
            ("CodeIgniter", "¿Soporta hot reload?", False),
            ("CodeIgniter", "¿Tiene alto rendimiento?", True),
            ("CodeIgniter", "¿Fue creado en los 2000s?", True),
            ("CodeIgniter", "¿Tiene admin panel integrado?", False),

            # ==================== SYMFONY ====================
            ("Symfony", "¿Es un lenguaje de programación?", False),
            ("Symfony", "¿Se usa para desarrollo web?", True),
            ("Symfony", "¿Es de código abierto?", True),
            ("Symfony", "¿Se ejecuta en el navegador?", False),
            ("Symfony", "¿Es un framework?", True),
            ("Symfony", "¿Se usa para backend?", True),
            ("Symfony", "¿Es una base de datos?", False),
            ("Symfony", "¿Sigue el patrón MVC?", True),
            ("Symfony", "¿Tiene un ORM integrado?", True),
            ("Symfony", "¿Se usa en startups?", True),
            ("Symfony", "¿Se usa en empresas grandes (enterprise)?", True),
            ("Symfony", "¿Tiene certificaciones oficiales?", False),
            ("Symfony", "¿Tiene una comunidad activa?", True),
            ("Symfony", "¿Es mantenido por una gran empresa?", False),
            ("Symfony", "¿Tiene alta demanda laboral?", True),
            ("Symfony", "¿Requiere build system?", False),
            ("Symfony", "¿Soporta hot reload?", False),
            ("Symfony", "¿Tiene dependency injection?", True),
            ("Symfony", "¿Organiza conferencias anuales?", True),
            ("Symfony", "¿Fue creado en los 2000s?", True),

            # ==================== RUBY ON RAILS ====================
            ("Ruby on Rails", "¿Es un lenguaje de programación?", False),
            ("Ruby on Rails", "¿Se usa para desarrollo web?", True),
            ("Ruby on Rails", "¿Es de código abierto?", True),
            ("Ruby on Rails", "¿Se ejecuta en el navegador?", False),
            ("Ruby on Rails", "¿Es un framework?", True),
            ("Ruby on Rails", "¿Se usa para backend?", True),
            ("Ruby on Rails", "¿Es una base de datos?", False),
            ("Ruby on Rails", "¿Sigue el patrón MVC?", True),
            ("Ruby on Rails", "¿Tiene un ORM integrado?", True),
            ("Ruby on Rails", "¿Se usa en startups?", True),
            ("Ruby on Rails", "¿Se usa en empresas grandes (enterprise)?", True),
            ("Ruby on Rails", "¿Tiene una comunidad activa?", True),
            ("Ruby on Rails", "¿Tiene alta demanda laboral?", True),
            ("Ruby on Rails", "¿Requiere build system?", False),
            ("Ruby on Rails", "¿Soporta hot reload?", True),
            ("Ruby on Rails", "¿Organiza conferencias anuales?", True),
            ("Ruby on Rails", "¿Fue creado en los 2000s?", True),
            ("Ruby on Rails", "¿Tiene admin panel integrado?", False),
        ]

        # Mapear nombres a objetos
        tech_map = {tech.name: tech for tech in technologies}
        char_map = {char.question: char for char in characteristics}

        # Insertar relaciones
        for tech_name, char_question, value in relationships:
            tech = tech_map[tech_name]
            char = char_map[char_question]

            stmt = technology_characteristics.insert().values(
                technology_id=tech.id,
                characteristic_id=char.id,
                value=value
            )
            db.execute(stmt)

        db.commit()
        print("="*60)
        print("Base de datos inicializada con éxito!")
        print("="*60)
        print(f"Tecnologías agregadas: {len(technologies)}")
        print(f"Características (preguntas) agregadas: {len(characteristics)}")
        print(f"Relaciones agregadas: {len(relationships)}")
        print("="*60)
        print("\nTecnologías por categoría:")
        print(f"  - Lenguajes: 9 (Python, JavaScript, Java, TypeScript, Go, Rust, PHP, C#, Ruby)")
        print(f"  - Frameworks Backend: 10 (Django, FastAPI, Flask, Spring, Express, Laravel, CodeIgniter, Symfony, Rails, .NET)")
        print(f"  - Frameworks Frontend: 4 (React, Vue, Angular, Svelte)")
        print(f"  - Runtimes: 2 (Node.js, Deno)")
        print(f"  - Bases de Datos: 5 (PostgreSQL, MongoDB, MySQL, Redis, SQLite)")
        print(f"  - Herramientas DevOps: 4 (Docker, Kubernetes, Git, Jenkins)")
        print(f"  - Gestores de Paquetes: 2 (npm, pip)")
        print(f"\n  TOTAL: {len(technologies)} tecnologías")
        print("="*60)

    except Exception as e:
        print(f"Error al inicializar la base de datos: {e}")
        import traceback
        traceback.print_exc()
        db.rollback()
    finally:
        db.close()


if __name__ == "__main__":
    init_sample_data()
