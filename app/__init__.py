from flask import Flask
from flask_wtf.csrf import generate_csrf
from config.settings import Config
from .extensions import db,migrate,jwt,csrf,init_celery
from .auth.routes import auth_bp
from .dashboard.routes import dashboard_bp
from .connections.routes import connections_bp
from .pipelines.routes import pipelines_bp
from .monitoring.routes import monitoring_bp
from .reports.routes import reports_bp
from .scheduler.routes import scheduler_bp
from .api.routes import api_bp

def create_app():
 app=Flask(__name__); app.config.from_object(Config)
 db.init_app(app); migrate.init_app(app,db); jwt.init_app(app); csrf.init_app(app); init_celery(app)
 for bp in [auth_bp,dashboard_bp,connections_bp,pipelines_bp,monitoring_bp,reports_bp,scheduler_bp]: app.register_blueprint(bp)
 app.register_blueprint(api_bp,url_prefix='/api')
 @app.context_processor
 def inject_csrf_token():
  return dict(csrf_token=generate_csrf)
 @app.get('/health')
 def h(): return {'status':'ok'}
 return app
