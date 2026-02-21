FROM python:3.11-slim

WORKDIR /app

COPY general /app/general
COPY backend/requirements.txt .
COPY backend/main.py .

RUN pip install --no-cache-dir -r requirements.txt

ENV PYTHONPATH=/app

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
