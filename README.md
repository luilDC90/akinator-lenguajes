# akinator-lenguajes

Un juego Akinator interactivo que adivina tecnologías (lenguajes de programación, frameworks, herramientas, etc.) basándose en las respuestas del usuario a una serie de preguntas.

## Características

- **Backend**: FastAPI (Python) con SQLite
- **Frontend**: Vue.js 3 con Vite y diseño moderno
- **Base de datos**: SQLite con datos precargados de tecnologías populares
- **Contenedorización**: Docker y Docker Compose para fácil despliegue
- **106 Preguntas**: Sistema inteligente con descripciones educativas
- **Algoritmo Mejorado**: Filtrado inteligente que requiere mínimo 5 preguntas antes de adivinar
- **Opción "No sé"**: Permite saltar preguntas que no conoces
- **Panel Educativo**: Descripciones en tiempo real que explican conceptos técnicos
- **Diseño Responsive**: Se adapta a diferentes tamaños de pantalla
- **Verificación de Respuestas**: Compara tus respuestas con cualquier tecnología al finalizar
- **Vista de Tecnologías**: Explora y edita características de todas las tecnologías
- **SQLite Web**: Interfaz web para gestionar la base de datos directamente

## Tecnologías Incluidas

El sistema incluye **38 tecnologías** con **106 preguntas** organizadas en múltiples categorías:

### Lenguajes de Programación (9)
Python, JavaScript, Java, TypeScript, Go, Rust, PHP, C#, Ruby

### Frameworks Backend (10)
Django, FastAPI, Flask, Spring, Express.js, Laravel, **CodeIgniter**, **Symfony**, **Ruby on Rails**, .NET Core

### Frameworks Frontend (4)
React, Vue.js, Angular, Svelte

### Runtimes (2)
Node.js, Deno

### Bases de Datos (5)
PostgreSQL, MongoDB, MySQL, Redis, SQLite

### Herramientas DevOps (4)
Docker, Kubernetes, Git, Jenkins

### Gestores de Paquetes (4)
npm, pip, npx, Composer

## Categorías de Preguntas (106 preguntas)

El sistema utiliza **106 preguntas inteligentes** organizadas en diferentes categorías para identificar la tecnología. Muchas preguntas técnicas incluyen **descripciones educativas** que explican conceptos complejos:

### Categorías Principales

- **Tipo** (17): Identifica si es lenguaje, framework, BD, herramienta, runtime, ORM, MVC, etc.
- **Uso** (3): Desarrollo web, backend, contenedores
- **Características Técnicas** (25):
  - Paradigmas de programación (funcional, OOP)
  - Tipado (estático, dinámico, inferencia, duck typing, null safety)
  - Características del lenguaje (generics, decoradores, pattern matching, macros)
  - Gestión de memoria (manual, GC, punteros)
  - Sintaxis (list comprehensions, string interpolation, sobrecarga de operadores)
- **Industria** (15): ML, data science, juegos, mobile, blockchain, IoT, cloud, fintech
- **Entorno** (1): Navegador
- **Técnicas Específicas** (10): Virtual DOM, hooks, programación reactiva, JIT compilation
- **Ecosistema** (4): Gestores de paquetes, LTS, multiplataforma, paradigmas múltiples
- **Comunidad** (7): Actividad, mantenimiento, jobs, RFC, fundaciones, conferencias
- **Rendimiento** (10): Performance, concurrencia, latency, throughput, vectorización, memory efficiency
- **Origen/Historia** (7): Creadores (Microsoft, Google), década de creación
- **Frontend** (2): JSX, two-way data binding
- **Base de Datos** (6): Relacional, ACID, in-memory, foreign keys, stored procedures, full-text search
- **Herramientas de Desarrollo** (7): REPL, build system, hot reload, formateador, linter, dependency injection
- **Ejecución** (5): Interpretado, compilado (nativo, bytecode, JS), cross-compilation
- **DevOps** (3): IaC, CI/CD, service discovery

### Descripciones Educativas

Las preguntas técnicas incluyen descripciones que aparecen durante el juego para ayudar a los usuarios a entender conceptos:

- **Virtual DOM**: "Representación en memoria del DOM real, optimizando actualizaciones de UI"
- **JIT compilation**: "Just-In-Time compila código durante la ejecución para mejorar el rendimiento"
- **Duck typing**: "Verifica comportamiento en runtime: 'si camina como pato y grazna como pato, es un pato'"
- **Pattern matching**: "Estructura de control que compara valores contra patrones, como switch mejorado"
- **ACID**: "Atomicidad, Consistencia, Aislamiento, Durabilidad - garantías de integridad de datos"

Y muchas más explicaciones para hacer el juego educativo.

## Requisitos

- Docker
- Docker Compose

## Instalación y Ejecución

### Con Docker (Recomendado)

1. Clonar el repositorio:
```bash
git clone git@github.com:luilDC90/akinator-lenguajes.git
cd akinator-lenguajes
```

2. Iniciar los contenedores:
```bash
docker compose up --build
```

3. Acceder a la aplicación:
   - Frontend: http://localhost:5173
   - Backend API: http://localhost:8000
   - Documentación API: http://localhost:8000/docs
   - SQLite Web (gestión de BD): http://localhost:8080

### Sin Docker

#### Backend

1. Navegar al directorio del backend:
```bash
cd backend
```

2. Crear un entorno virtual:
```bash
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate
```

3. Instalar dependencias:
```bash
pip install -r requirements.txt
```

4. Inicializar la base de datos:
```bash
python database/init_data.py
```

5. Iniciar el servidor:
```bash
uvicorn app.main:app --reload
```

#### Frontend

1. Navegar al directorio del frontend:
```bash
cd frontend
```

2. Instalar dependencias:
```bash
npm install
```

3. Iniciar el servidor de desarrollo:
```bash
npm run dev
```

## Estructura del Proyecto

```
akinator-lenguajes/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py          # Aplicación FastAPI principal
│   │   ├── models.py        # Modelos SQLAlchemy
│   │   ├── schemas.py       # Esquemas Pydantic
│   │   └── database.py      # Configuración de la base de datos
│   ├── database/
│   │   ├── akinator.db      # Base de datos SQLite (en el host)
│   │   ├── init_data.py     # Script de inicialización de datos
│   │   └── questions_data.py # Definición de preguntas
│   ├── Dockerfile
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   └── TechnologiesView.vue  # Vista de tecnologías
│   │   ├── services/
│   │   │   └── api.js       # Cliente API
│   │   ├── App.vue          # Componente principal
│   │   ├── main.js
│   │   └── style.css
│   ├── Dockerfile
│   ├── package.json
│   └── vite.config.js
├── docker-compose.yml
├── .gitignore
└── README.md
```

## Cómo Jugar

1. Piensa en una tecnología (lenguaje de programación, framework, herramienta, etc.)
2. Haz clic en "Comenzar Juego"
3. Responde a cada pregunta:
   - **✓ Sí**: La tecnología cumple con esa característica
   - **✗ No**: La tecnología NO cumple con esa característica
   - **? No sé**: No estás seguro o no conoces ese concepto
4. Lee las descripciones educativas en el panel lateral (aparecen para preguntas técnicas)
5. El sistema intentará adivinar tu tecnología después de al menos 5 preguntas
6. Confirma si la respuesta es correcta o no

## Algoritmo Inteligente

El sistema usa un algoritmo de filtrado progresivo mejorado:

- **Filtrado Inteligente**: Solo elimina tecnologías que explícitamente NO cumplen con la característica
- **Manejo de "No sé"**: Mantiene todas las tecnologías cuando no estás seguro
- **Mínimo de Preguntas**: Requiere al menos 5 preguntas antes de adivinar (hace el juego más educativo)
- **Información Incompleta**: Si no hay datos sobre una característica para una tecnología, la mantiene como posible
- **Precisión Gradual**: Adivina cuando queda 1 tecnología después de 5+ preguntas, o cuando quedan 2-3 después de 8+ preguntas

## API Endpoints

### Juego
- `GET /` - Mensaje de bienvenida
- `POST /game/start` - Inicia un nuevo juego
- `POST /game/answer` - Procesa una respuesta del jugador
- `POST /game/confirm` - Confirma si la adivinanza fue correcta
- `GET /game/{session_id}/compare/{tech_id}` - Compara respuestas del usuario con una tecnología

### Tecnologías
- `GET /technologies` - Lista todas las tecnologías disponibles
- `GET /technologies/{tech_id}` - Obtiene una tecnología específica con sus características
- `PUT /technologies/{tech_id}/characteristics/{char_id}` - Actualiza valor y justificación de una característica

## Gestión de la Base de Datos

### Ubicación

La base de datos SQLite se encuentra en:
```
backend/database/akinator.db
```

### Interfaz Web (SQLite Web)

Accede a http://localhost:8080 para gestionar la base de datos visualmente:
- Ver y editar tecnologías
- Modificar características
- Ejecutar consultas SQL personalizadas
- Exportar/importar datos

### Vista de Tecnologías

Desde la aplicación, accede al botón 📚 para:
- Ver todas las tecnologías y sus características
- Editar valores (Sí/No) y justificaciones
- Explorar las relaciones completas

## Personalización

### Agregar Nuevas Tecnologías

Puedes modificar el archivo `backend/database/init_data.py` para agregar más tecnologías, preguntas y relaciones:

1. **Agregar tecnologías**: Añade al array `technologies` (línea ~24)
   ```python
   Technology(name="NombreTech", description="Descripción", category="categoria")
   ```

2. **Agregar preguntas**: Añade al array `characteristics` (línea ~77)
   ```python
   Characteristic(question="¿Tu pregunta?", category="categoria")
   ```

3. **Definir relaciones**: Añade al array `relationships` (línea ~152)
   ```python
   ("NombreTech", "¿Tu pregunta?", True/False)
   ```

4. **Regenerar la base de datos**:
   ```bash
   # Eliminar la base de datos actual
   rm backend/database/akinator.db

   # Ejecutar el script de inicialización
   docker exec akinator-backend python3 database/init_data.py
   ```

### Modificar Estilos

Los estilos se encuentran en `frontend/src/style.css`. Puedes personalizar:
- Colores (variables CSS en `:root`)
- Tipografía
- Diseño de botones y tarjetas

## Desarrollo

### Backend

El backend está construido con FastAPI y usa SQLAlchemy para manejar la base de datos SQLite. El algoritmo del juego funciona:

1. Filtrando tecnologías basándose en las respuestas del usuario
2. Seleccionando la siguiente pregunta que no se haya hecho
3. Determinando cuándo hacer una adivinanza (cuando queda solo una opción)

### Frontend

El frontend usa Vue 3 Composition API con Vite como build tool. El estado del juego se maneja con refs reactivas y se comunica con el backend a través de Axios.

## Licencia

MIT

## Contribuciones

Las contribuciones son bienvenidas. Por favor:

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## Autor

Luis DC
