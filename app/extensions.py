from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_jwt_extended import JWTManager
from flask_wtf.csrf import CSRFProtect
from celery import Celery

db=SQLAlchemy(); migrate=Migrate(); jwt=JWTManager(); csrf=CSRFProtect(); celery=Celery(__name__)
def init_celery(app):
 celery.conf.update(broker_url=app.config['CELERY_BROKER_URL'],result_backend=app.config['CELERY_RESULT_BACKEND'])
 class CTask(celery.Task):
  def __call__(self,*a,**k):
   with app.app_context(): return self.run(*a,**k)
 celery.Task=CTask
