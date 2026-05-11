from app import create_app
from app.extensions import db
from app.models import User
app=create_app()
with app.app_context():
 db.create_all()
 if not User.query.filter_by(username='admin').first():
  u=User(username='admin',email='admin@localhost',role='Admin'); u.set_password('Admin@123'); db.session.add(u); db.session.commit(); print('admin/Admin@123 created')
