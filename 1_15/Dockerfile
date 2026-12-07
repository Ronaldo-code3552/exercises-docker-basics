FROM python:3.11-slim

WORKDIR /usr/src/app

# Copiamos primero solo las dependencias (truco de caché que ya conoces)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Ahora copiamos el resto del código
COPY app.py .

EXPOSE 5000

CMD ["python", "app.py"]