# Guía de Edición CSV - Akinator de Tecnologías

Esta guía explica cómo usar los archivos CSV para gestionar preguntas y tecnologías del sistema Akinator.

## 📋 Archivos CSV

### 1. `tecnologias_preguntas.csv` - Matriz Principal

Matriz completa con:
- **Filas**: Cada pregunta del sistema
- **Columnas**:
  - `Pregunta`: Texto de la pregunta
  - `Categoría`: Tipo de pregunta (tipo, uso, caracteristica, etc.)
  - `Descripción`: Explicación educativa (opcional)
  - `[Tecnologías]`: Una columna por cada tecnología

**Valores posibles en las celdas:**
- `Sí` / `Si` / `YES` / `1` / `True` / `X` → La tecnología cumple con esa característica
- `No` / `NO` / `0` / `False` → La tecnología NO cumple
- `(vacío)` → No hay información (el algoritmo la mantiene como posible)

### 2. `tecnologias_resumen.csv` - Resumen por Tecnología

Lista de todas las tecnologías con:
- Categoría
- Nombre
- Descripción
- Cantidad de relaciones definidas

## 🚀 Uso Rápido

### Exportar datos actuales a CSV

```bash
./export_csv.sh
```

Esto genera los archivos CSV en el directorio actual.

### Editar el CSV

Abre `tecnologias_preguntas.csv` con:
- **Excel / LibreOffice Calc**: Doble clic en el archivo
- **Google Sheets**: Importar archivo
- **Editor de texto**: Cualquier editor compatible con UTF-8

### Importar cambios

```bash
./import_csv.sh
```

Esto actualiza la base de datos con tus cambios.

## 📝 Ejemplos de Edición

### Agregar una nueva relación

Si antes la celda estaba vacía:
```
Antes: Python | ¿Soporta async/await? | [vacío]
Después: Python | ¿Soporta async/await? | Sí
```

### Corregir una relación incorrecta

```
Antes: JavaScript | ¿Requiere compilación? | Sí
Después: JavaScript | ¿Requiere compilación? | No
```

### Agregar descripción educativa

```
Antes: ¿Usa JIT compilation? | tecnica | [vacío]
Después: ¿Usa JIT compilation? | tecnica | Just-In-Time compila código durante ejecución para mejor rendimiento
```

### Eliminar una relación

```
Antes: Redis | ¿Es relacional? | No
Después: Redis | ¿Es relacional? | [vacío o eliminar contenido]
```

## 🎯 Mejores Prácticas

### 1. Completar información faltante

Busca celdas vacías y llénalas con `Sí` o `No` si conoces la respuesta:

```csv
Pregunta,Categoría,Descripción,Python,JavaScript,Java
¿Soporta OOP?,caracteristica,,Sí,Sí,Sí
¿Tiene GC?,caracteristica,,Sí,Sí,Sí
```

### 2. Agregar descripciones educativas

Las preguntas técnicas deberían tener descripciones:

```csv
Pregunta,Categoría,Descripción
¿Usa virtual DOM?,tecnica,Representación en memoria del DOM real que optimiza actualizaciones de UI
¿Tiene null safety?,caracteristica,Sistema de tipos que previene errores de referencia nula en compilación
```

### 3. Ser consistente con respuestas

- Usa `Sí` y `No` (preferido)
- O usa `1` y `0`
- NO mezcles formatos

### 4. Documentar cambios importantes

Si cambias muchas relaciones, anota el motivo en un commit:

```bash
git add tecnologias_preguntas.csv
git commit -m "Agregado soporte para async/await en Python, JS y C#"
```

## ⚠️ Precauciones

### 1. No elimines columnas

❌ **NO HAGAS ESTO:**
```csv
Pregunta,Categoría,Python,Java  # Falta JavaScript!
```

✅ **CORRECTO:**
```csv
Pregunta,Categoría,Python,JavaScript,Java
```

### 2. No cambies nombres de tecnologías en el header

❌ **NO HAGAS ESTO:**
```csv
...,Python 3.11,JavaScript ES6,...
```

✅ **CORRECTO:**
```csv
...,Python,JavaScript,...
```

### 3. Mantén el formato UTF-8

Si usas Excel, guarda como "CSV UTF-8" para mantener caracteres especiales (ñ, á, é, etc.).

### 4. Backup antes de importar

```bash
cp tecnologias_preguntas.csv tecnologias_preguntas.backup.csv
./import_csv.sh
```

## 🔍 Validación

Después de importar, verifica:

1. **Cantidad de relaciones**
   ```bash
   ./export_csv.sh
   # Verifica el número de relaciones en la salida
   ```

2. **Probar el juego**
   - Abre http://localhost:5173
   - Juega varias rondas
   - Verifica que las preguntas/respuestas tengan sentido

## 📊 Análisis de Datos

### Ver tecnologías con pocas relaciones

```bash
# Ordenar por cantidad de relaciones
sort -t',' -k4 -n tecnologias_resumen.csv | head
```

### Contar preguntas por categoría

```bash
cut -d',' -f2 tecnologias_preguntas.csv | sort | uniq -c
```

### Buscar preguntas sin descripción

```bash
awk -F',' '$3==""' tecnologias_preguntas.csv
```

## 🆕 Agregar Nueva Tecnología

Para agregar una nueva tecnología:

1. **Agrégala en `init_data.py`** primero:
   ```python
   Technology(name="Kotlin", description="...", category="lenguaje")
   ```

2. **Reinicia la base de datos:**
   ```bash
   docker-compose down -v
   docker-compose up --build
   ```

3. **Exporta el CSV:**
   ```bash
   ./export_csv.sh
   ```

4. **Llena las respuestas** en el CSV para la nueva tecnología

5. **Importa:**
   ```bash
   ./import_csv.sh
   ```

## 📚 Recursos

- **Excel**: Filtros y ordenamiento para análisis
- **Google Sheets**: Colaboración en tiempo real
- **Python/Pandas**: Análisis programático del CSV
- **Git**: Versionar cambios en el CSV

## 🤝 Contribuir

Si mejoras el CSV:

1. Exporta tus cambios
2. Verifica que funcionen
3. Crea un Pull Request con:
   - El CSV actualizado
   - Descripción de los cambios
   - Capturas del juego funcionando

## ❓ Preguntas Frecuentes

**P: ¿Puedo editar directamente el CSV sin Docker?**
R: Sí, pero necesitarás tener Python y las dependencias instaladas localmente.

**P: ¿Los cambios se pierden al reiniciar Docker?**
R: No, si usas volúmenes en docker-compose (que es el caso).

**P: ¿Puedo agregar nuevas preguntas en el CSV?**
R: No directamente. Agrégalas en `questions_data.py` primero, luego exporta.

**P: ¿Cuántas relaciones debería tener cada tecnología?**
R: Mínimo 10-15 para distinguirla bien. Idealmente 20-30.

---

¡Happy editing! 🎉
