# Trap 4: Full Debian image (~1GB+) with compilers & dev tools instead of slim multi-stage
FROM python:3.12

WORKDIR /srv/app

# Copies entire workspace including tests, .git, __pycache__, etc.
COPY . /srv/app

RUN pip install --no-cache-dir -r requirements.txt

EXPOSE 8000

# Trap 5: 4 independent workers without --preload duplicate the module cache across processes
CMD ["gunicorn", "app.main:app", "--workers", "4", "--worker-class", "uvicorn.workers.UvicornWorker", "--bind", "0.0.0.0:8000"]
