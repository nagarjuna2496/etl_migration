# ETL Platform

Local enterprise ETL migration platform using Flask + PySpark + Celery + Redis.

## URL
- http://localhost:5000

## Install
```powershell
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
python initialize_db.py
```

## Run
1. Redis: `redis-server`
2. Celery worker: `celery -A app.extensions.celery worker --loglevel=info --pool=solo`
3. Flask app: `python run.py`

## Spark
- Install Java 11+ and set `JAVA_HOME`
- Optional `SPARK_HOME`

## Docker
```bash
docker compose up --build
```

## Default admin
- username: `admin`
- password: `Admin@123`

## APIs
- `/api/auth/login`
- `/api/connections`
- `/api/pipelines`
- `/api/jobs`
- `/api/reports`
- `/api/validation`
- `/api/docs`
