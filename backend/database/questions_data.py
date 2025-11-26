"""
Definición de preguntas con descripciones técnicas
"""

QUESTIONS = [
    # ==================== PREGUNTAS BÁSICAS (1-12) ====================
    {
        "question": "¿Es un lenguaje de programación?",
        "category": "tipo",
        "description": None
    },
    {
        "question": "¿Se usa para desarrollo web?",
        "category": "uso",
        "description": None
    },
    {
        "question": "¿Tiene tipado estático?",
        "category": "caracteristica",
        "description": "El tipado estático verifica los tipos de datos en tiempo de compilación, detectando errores antes de ejecutar el programa"
    },
    {
        "question": "¿Es de código abierto?",
        "category": "caracteristica",
        "description": "Software cuyo código fuente es público y puede ser modificado y distribuido libremente"
    },
    {
        "question": "¿Se ejecuta en el navegador?",
        "category": "entorno",
        "description": None
    },
    {
        "question": "¿Es un framework?",
        "category": "tipo",
        "description": "Estructura de software que proporciona una base para desarrollar aplicaciones"
    },
    {
        "question": "¿Se usa para backend?",
        "category": "uso",
        "description": "El backend es la parte del servidor que procesa lógica, bases de datos y APIs"
    },
    {
        "question": "¿Es una base de datos?",
        "category": "tipo",
        "description": None
    },
    {
        "question": "¿Requiere compilación?",
        "category": "caracteristica",
        "description": "La compilación traduce el código fuente a código máquina antes de ejecutarlo"
    },
    {
        "question": "¿Es NoSQL?",
        "category": "caracteristica",
        "description": "Base de datos no relacional que no usa tablas tradicionales ni SQL estándar"
    },
    {
        "question": "¿Es una herramienta de DevOps?",
        "category": "tipo",
        "description": "DevOps combina desarrollo y operaciones para automatizar y mejorar el proceso de entrega de software"
    },
    {
        "question": "¿Se usa para contenedores?",
        "category": "uso",
        "description": "Los contenedores empaquetan aplicaciones con sus dependencias para ejecutarse de forma aislada"
    },

    # ==================== PREGUNTAS DE TIPO EXPANDIDAS (13-17) ====================
    {
        "question": "¿Tiene un ORM integrado?",
        "category": "tipo",
        "description": "ORM (Object-Relational Mapping) traduce objetos de código a tablas de base de datos automáticamente"
    },
    {
        "question": "¿Sigue el patrón MVC?",
        "category": "tipo",
        "description": "MVC (Model-View-Controller) separa la lógica de negocio, presentación y control de flujo"
    },
    {
        "question": "¿Es un runtime o entorno de ejecución?",
        "category": "tipo",
        "description": "Entorno que permite ejecutar código de un lenguaje específico"
    },
    {
        "question": "¿Es un gestor de paquetes?",
        "category": "tipo",
        "description": "Herramienta que automatiza la instalación, actualización y gestión de dependencias"
    },
    {
        "question": "¿Es un sistema de control de versiones?",
        "category": "tipo",
        "description": "Sistema que rastrea cambios en archivos y permite colaboración entre desarrolladores"
    },

    # ==================== PREGUNTAS DE INDUSTRIA (18-22) ====================
    {
        "question": "¿Se usa en bancos o fintech?",
        "category": "industria",
        "description": "Fintech es tecnología financiera: bancos digitales, pagos, criptomonedas, etc."
    },
    {
        "question": "¿Se usa en startups?",
        "category": "industria",
        "description": None
    },
    {
        "question": "¿Se usa en empresas grandes (enterprise)?",
        "category": "industria",
        "description": "Software enterprise está diseñado para organizaciones grandes con necesidades complejas"
    },
    {
        "question": "¿Tiene certificaciones oficiales?",
        "category": "industria",
        "description": None
    },

    # ==================== PREGUNTAS TÉCNICAS ESPECÍFICAS (23-50) ====================
    {
        "question": "¿Usa virtual DOM?",
        "category": "tecnica",
        "description": "Virtual DOM es una representación en memoria del DOM real, optimizando actualizaciones de UI"
    },
    {
        "question": "¿Tiene sistema de hooks?",
        "category": "tecnica",
        "description": "Hooks permiten usar estado y otras características en componentes funcionales"
    },
    {
        "question": "¿Soporta programación reactiva?",
        "category": "tecnica",
        "description": "Paradigma basado en flujos de datos y propagación automática de cambios"
    },
    {
        "question": "¿Tiene tipado duck typing?",
        "category": "tecnica",
        "description": "Duck typing verifica comportamiento en runtime: 'si camina como pato y grazna como pato, es un pato'"
    },
    {
        "question": "¿Usa JIT compilation?",
        "category": "tecnica",
        "description": "Just-In-Time compila código durante la ejecución para mejorar el rendimiento"
    },
    {
        "question": "¿Soporta programación funcional?",
        "category": "caracteristica_tecnica",
        "description": "Paradigma que trata la computación como evaluación de funciones matemáticas, evitando estado mutable"
    },
    {
        "question": "¿Soporta programación orientada a objetos?",
        "category": "caracteristica_tecnica",
        "description": "Paradigma basado en objetos que encapsulan datos y comportamiento"
    },
    {
        "question": "¿Tiene inferencia de tipos?",
        "category": "caracteristica_tecnica",
        "description": "El compilador deduce automáticamente los tipos de datos sin declararlos explícitamente"
    },
    {
        "question": "¿Tiene manejo de excepciones?",
        "category": "caracteristica_tecnica",
        "description": "Mecanismo para capturar y manejar errores durante la ejecución (try-catch)"
    },
    {
        "question": "¿Soporta metaprogramación?",
        "category": "caracteristica_tecnica",
        "description": "Capacidad de un programa para tratarse a sí mismo como datos, modificando su estructura"
    },
    {
        "question": "¿Tiene generics o plantillas?",
        "category": "caracteristica_tecnica",
        "description": "Permiten escribir código que funciona con diferentes tipos de datos sin repetición"
    },
    {
        "question": "¿Usa memoria manual?",
        "category": "caracteristica_tecnica",
        "description": "El programador debe gestionar manualmente la asignación y liberación de memoria"
    },
    {
        "question": "¿Tiene sobrecarga de operadores?",
        "category": "caracteristica_tecnica",
        "description": "Permite redefinir el comportamiento de operadores (+, -, *, etc.) para tipos personalizados"
    },
    {
        "question": "¿Soporta decoradores/anotaciones?",
        "category": "caracteristica_tecnica",
        "description": "Sintaxis para modificar o extender comportamiento de funciones/clases"
    },
    {
        "question": "¿Tiene pattern matching?",
        "category": "caracteristica_tecnica",
        "description": "Estructura de control que compara valores contra patrones, como switch mejorado"
    },
    {
        "question": "¿Usa prototipos en lugar de clases?",
        "category": "caracteristica_tecnica",
        "description": "Modelo de herencia basado en objetos existentes (prototipos) en vez de clases"
    },
    {
        "question": "¿Tiene system de macros?",
        "category": "caracteristica_tecnica",
        "description": "Permiten generar código en tiempo de compilación mediante transformaciones"
    },
    {
        "question": "¿Usa punteros explícitos?",
        "category": "caracteristica_tecnica",
        "description": "Variables que almacenan direcciones de memoria de otras variables"
    },
    {
        "question": "¿Tiene null safety?",
        "category": "caracteristica_tecnica",
        "description": "Sistema de tipos que previene errores de referencia nula en tiempo de compilación"
    },
    {
        "question": "¿Soporta múltiple herencia?",
        "category": "caracteristica_tecnica",
        "description": "Capacidad de una clase para heredar de múltiples clases padre"
    },
    {
        "question": "¿Usa interfaces?",
        "category": "caracteristica_tecnica",
        "description": "Contratos que definen qué métodos debe implementar una clase"
    },
    {
        "question": "¿Tiene propiedades computadas?",
        "category": "caracteristica_tecnica",
        "description": "Propiedades calculadas dinámicamente basadas en otros valores"
    },
    {
        "question": "¿Soporta extension methods?",
        "category": "caracteristica_tecnica",
        "description": "Métodos que agregan funcionalidad a tipos existentes sin modificarlos"
    },
    {
        "question": "¿Tiene string interpolation?",
        "category": "caracteristica_tecnica",
        "description": "Inserción de variables directamente en strings: 'Hola ${name}'"
    },
    {
        "question": "¿Usa list comprehensions?",
        "category": "caracteristica_tecnica",
        "description": "Sintaxis concisa para crear listas basadas en listas existentes: [x*2 for x in list]"
    },

    # ==================== PREGUNTAS DE ECOSISTEMA (28-31) ====================
    {
        "question": "¿Tiene un gestor de paquetes propio?",
        "category": "ecosistema",
        "description": None
    },
    {
        "question": "¿Tiene LTS (Long Term Support)?",
        "category": "ecosistema",
        "description": "Versiones con soporte extendido para estabilidad en producción"
    },
    {
        "question": "¿Soporta múltiples paradigmas?",
        "category": "ecosistema",
        "description": "Permite programación funcional, OOP, procesal, etc. en el mismo lenguaje"
    },
    {
        "question": "¿Es multiplataforma?",
        "category": "ecosistema",
        "description": "Funciona en múltiples sistemas operativos (Windows, Mac, Linux)"
    },

    # ==================== PREGUNTAS DE COMUNIDAD (32-34) ====================
    {
        "question": "¿Tiene una comunidad activa?",
        "category": "comunidad",
        "description": None
    },
    {
        "question": "¿Es mantenido por una gran empresa?",
        "category": "comunidad",
        "description": None
    },
    {
        "question": "¿Tiene alta demanda laboral?",
        "category": "comunidad",
        "description": "Si hay muchas ofertas de trabajo y oportunidades laborales para esta tecnología"
    },

    # ==================== PREGUNTAS DE RENDIMIENTO (35-50) ====================
    {
        "question": "¿Tiene alto rendimiento?",
        "category": "rendimiento",
        "description": None
    },
    {
        "question": "¿Usa hilos o concurrencia?",
        "category": "rendimiento",
        "description": "Capacidad de ejecutar múltiples tareas simultáneamente"
    },
    {
        "question": "¿Tiene garbage collector?",
        "category": "rendimiento",
        "description": "Sistema automático que libera memoria no utilizada"
    },
    {
        "question": "¿Tiene baja latencia?",
        "category": "rendimiento",
        "description": "Tiempo de respuesta bajo, crítico en trading, juegos, real-time systems"
    },
    {
        "question": "¿Tiene alto throughput?",
        "category": "rendimiento",
        "description": "Capacidad de procesar gran cantidad de transacciones/peticiones por segundo"
    },
    {
        "question": "¿Soporta multithreading nativo?",
        "category": "rendimiento",
        "description": "Soporte a nivel del lenguaje para ejecutar múltiples hilos en paralelo"
    },
    {
        "question": "¿Tiene memory pooling?",
        "category": "rendimiento",
        "description": "Técnica de pre-asignar memoria para reducir overhead de asignaciones dinámicas"
    },
    {
        "question": "¿Usa zero-copy operations?",
        "category": "rendimiento",
        "description": "Operaciones que evitan copiar datos en memoria, mejorando performance"
    },
    {
        "question": "¿Soporta vectorization?",
        "category": "rendimiento",
        "description": "Procesamiento de múltiples datos con una sola instrucción (SIMD)"
    },
    {
        "question": "¿Es memory-efficient?",
        "category": "rendimiento",
        "description": "Uso optimizado de memoria RAM"
    },

    # ==================== PREGUNTAS DE ORIGEN (38-47) ====================
    {
        "question": "¿Se originó en Microsoft?",
        "category": "origen",
        "description": None
    },
    {
        "question": "¿Fue creado por Google?",
        "category": "origen",
        "description": None
    },
    {
        "question": "¿Tiene más de 20 años?",
        "category": "origen",
        "description": None
    },
    {
        "question": "¿Fue creado en los 90s?",
        "category": "historia",
        "description": None
    },
    {
        "question": "¿Fue creado en los 2000s?",
        "category": "historia",
        "description": None
    },
    {
        "question": "¿Fue creado en los 2010s?",
        "category": "historia",
        "description": None
    },
    {
        "question": "¿Fue creado por una sola persona?",
        "category": "historia",
        "description": None
    },

    # ==================== PREGUNTAS FRONTEND ====================
    {
        "question": "¿Usa JSX?",
        "category": "tecnica_frontend",
        "description": "Sintaxis que permite escribir HTML dentro de JavaScript"
    },
    {
        "question": "¿Tiene two-way data binding?",
        "category": "tecnica_frontend",
        "description": "Sincronización automática bidireccional entre modelo y vista"
    },

    # ==================== PREGUNTAS BD ====================
    {
        "question": "¿Es relacional?",
        "category": "tipo_bd",
        "description": "Base de datos que organiza datos en tablas relacionadas mediante claves"
    },
    {
        "question": "¿Soporta transacciones ACID?",
        "category": "tipo_bd",
        "description": "ACID: Atomicidad, Consistencia, Aislamiento, Durabilidad - garantías de integridad de datos"
    },
    {
        "question": "¿Es en memoria (in-memory)?",
        "category": "tipo_bd",
        "description": "Almacena datos en RAM en vez de disco para máxima velocidad"
    },
    {
        "question": "¿Soporta foreign keys?",
        "category": "tipo_bd",
        "description": "Relaciones entre tablas que mantienen integridad referencial"
    },
    {
        "question": "¿Tiene stored procedures?",
        "category": "tipo_bd",
        "description": "Código SQL almacenado en la BD que se puede ejecutar como función"
    },
    {
        "question": "¿Soporta full-text search?",
        "category": "tipo_bd",
        "description": "Búsqueda avanzada en texto con relevancia, ranking y stemming"
    },

    # ==================== PREGUNTAS ADICIONALES ====================
    {
        "question": "¿Tiene admin panel integrado?",
        "category": "caracteristica",
        "description": "Panel administrativo incorporado para gestionar datos"
    },
    {
        "question": "¿Soporta async/await nativo?",
        "category": "caracteristica",
        "description": "Sintaxis nativa para manejar operaciones asíncronas de forma legible"
    },

    # ==================== INDUSTRIA EXPANDIDA ====================
    {
        "question": "¿Se usa en machine learning?",
        "category": "industria",
        "description": "Machine Learning: sistemas que aprenden patrones de datos sin programación explícita"
    },
    {
        "question": "¿Se usa en data science?",
        "category": "industria",
        "description": "Data Science: análisis y extracción de conocimiento de grandes cantidades de datos"
    },
    {
        "question": "¿Se usa en desarrollo de juegos?",
        "category": "industria",
        "description": None
    },
    {
        "question": "¿Se usa en mobile development?",
        "category": "industria",
        "description": None
    },
    {
        "question": "¿Se usa en blockchain?",
        "category": "industria",
        "description": "Blockchain: cadena de bloques descentralizada para criptomonedas y contratos inteligentes"
    },
    {
        "question": "¿Se usa en IoT?",
        "category": "industria",
        "description": "IoT (Internet of Things): dispositivos conectados que recopilan e intercambian datos"
    },
    {
        "question": "¿Se usa en cloud computing?",
        "category": "industria",
        "description": "Computación en la nube: servicios de infraestructura, plataformas y software en internet"
    },
    {
        "question": "¿Es común en DevOps culture?",
        "category": "industria",
        "description": None
    },

    # ==================== HERRAMIENTAS DE DESARROLLO ====================
    {
        "question": "¿Tiene un REPL?",
        "category": "herramientas",
        "description": "REPL (Read-Eval-Print Loop): consola interactiva para ejecutar código línea por línea"
    },
    {
        "question": "¿Requiere build system?",
        "category": "herramientas",
        "description": "Sistema de construcción que compila, empaqueta y optimiza el código"
    },
    {
        "question": "¿Soporta hot reload?",
        "category": "herramientas",
        "description": "Recarga automática de cambios sin reiniciar la aplicación"
    },
    {
        "question": "¿Tiene debugging tools integrados?",
        "category": "herramientas",
        "description": None
    },
    {
        "question": "¿Tiene formateador de código oficial?",
        "category": "herramientas",
        "description": "Herramienta que formatea código automáticamente según estándar"
    },
    {
        "question": "¿Tiene linter oficial?",
        "category": "herramientas",
        "description": "Linter: herramienta que analiza código en busca de errores y malas prácticas"
    },
    {
        "question": "¿Tiene dependency injection?",
        "category": "herramientas",
        "description": "Patrón que inyecta dependencias en vez de crearlas internamente, mejorando testabilidad"
    },

    # ==================== COMUNIDAD Y GOBERNANZA ====================
    {
        "question": "¿Tiene RFC process?",
        "category": "comunidad",
        "description": "RFC (Request for Comments): proceso formal para proponer cambios importantes"
    },
    {
        "question": "¿Tiene foundation detrás?",
        "category": "comunidad",
        "description": "Organización sin fines de lucro que gobierna el proyecto"
    },
    {
        "question": "¿Organiza conferencias anuales?",
        "category": "comunidad",
        "description": None
    },

    # ==================== COMPILACIÓN Y EJECUCIÓN ====================
    {
        "question": "¿Es interpreted en tiempo de ejecución?",
        "category": "ejecucion",
        "description": "El código se ejecuta directamente sin compilación previa"
    },
    {
        "question": "¿Compila a código nativo?",
        "category": "ejecucion",
        "description": "Se traduce directamente a código máquina del procesador"
    },
    {
        "question": "¿Compila a bytecode?",
        "category": "ejecucion",
        "description": "Se compila a código intermedio que ejecuta una máquina virtual"
    },
    {
        "question": "¿Compila a JavaScript?",
        "category": "ejecucion",
        "description": "Transpila a JavaScript para ejecutarse en navegadores"
    },
    {
        "question": "¿Tiene cross-compilation?",
        "category": "ejecucion",
        "description": "Compila para plataformas diferentes a la que se está usando"
    },

    # ==================== DEVOPS ====================
    {
        "question": "¿Es infrastructure as code?",
        "category": "devops",
        "description": "IaC: gestión de infraestructura mediante archivos de configuración versionados"
    },
    {
        "question": "¿Soporta CI/CD pipelines?",
        "category": "devops",
        "description": "CI/CD: Integración y Despliegue Continuo automatizado"
    },
    {
        "question": "¿Tiene service discovery?",
        "category": "devops",
        "description": "Mecanismo para que servicios se encuentren automáticamente en red"
    },
]
