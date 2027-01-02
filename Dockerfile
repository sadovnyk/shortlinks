FROM python:3.13-slim

WORKDIR /srv

ENV PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1

# Залежності окремим шаром: поки requirements.txt не змінився, шар береться з кешу
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY alembic.ini .
COPY migrations ./migrations
COPY app ./app

RUN useradd --system --no-create-home appuser
USER appuser

# CI передає сюди SHA коміту, а /health його показує
ARG APP_VERSION=dev
LABEL app=shortlinks
ENV APP_VERSION=$APP_VERSION

EXPOSE 8000
HEALTHCHECK --interval=5s --timeout=3s --start-period=10s --retries=5 \
  CMD ["python", "-c", "import urllib.request; urllib.request.urlopen('http://localhost:8000/health', timeout=2)"]

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
