import os
class Config:
 SECRET_KEY=os.getenv("SECRET_KEY","dev_secret")
 JWT_SECRET_KEY=os.getenv("JWT_SECRET_KEY","jwt_secret")
 SQLALCHEMY_DATABASE_URI=os.getenv("DATABASE_URL","sqlite:///metadata.db")
 SQLALCHEMY_TRACK_MODIFICATIONS=False
 REDIS_URL=os.getenv("REDIS_URL","redis://localhost:6379/0")
 CELERY_BROKER_URL=REDIS_URL
 CELERY_RESULT_BACKEND=REDIS_URL
