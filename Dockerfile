FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PORT=5000

WORKDIR /app

COPY monolithic_app/requirements.txt ./requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

COPY monolithic_app/ ./
RUN mkdir -p /app/database

VOLUME ["/app/database"]
EXPOSE 5000

CMD ["python", "app.py"]