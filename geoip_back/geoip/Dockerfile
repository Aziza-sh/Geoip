FROM python:3.11-slim

WORKDIR /app

COPY general /app/general
COPY geoip/requirements.txt .
COPY geoip/worker.py .

RUN python -m pip install --no-cache-dir -r requirements.txt

ENV PYTHONPATH=/app

CMD ["python", "worker.py"]
