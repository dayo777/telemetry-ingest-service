FROM python:3.12-slim AS builder
WORKDIR /srv/app
COPY requirements.txt .
RUN pip install --prefix=/install --no-cache-dir -r requirements.txt

FROM python:3.12-slim
WORKDIR /srv/app
COPY --from=builder /install /usr/local
COPY app ./app

EXPOSE 8000

CMD ["gunicorn", "app.main:app", \
    "--workers", "2", \
    "--worker-class", "uvicorn.workers.UvicornWorker", \
    "--preload", \
    "--bind", "0.0.0.0:8000"]
