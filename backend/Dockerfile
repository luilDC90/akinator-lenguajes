FROM python:3.11-slim

WORKDIR /app

# Copiar requirements y instalar dependencias
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiar el código de la aplicación
COPY . .

# Crear directorio para la base de datos
RUN mkdir -p /app/database

# Exponer el puerto
EXPOSE 8000

# Comando para iniciar la aplicación
CMD ["sh", "-c", "python database/init_data.py && uvicorn app.main:app --host 0.0.0.0 --port 8000"]
