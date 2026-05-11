from flask import Blueprint,render_template,request,redirect,url_for,flash
from flask_jwt_extended import create_access_token
from app.models import User
from app.extensions import db
auth_bp=Blueprint('auth',__name__,url_prefix='/auth')
@auth_bp.route('/login',methods=['GET','POST'])
def login():
 if request.method=='POST':
  u=User.query.filter_by(username=request.form.get('username')).first()
  if u and u.check_password(request.form.get('password','')):
   t=create_access_token(identity=u.username); r=redirect(url_for('dashboard.index')); r.set_cookie('access_token',t,httponly=True); return r
  flash('Invalid credentials','danger')
 return render_template('login.html')
@auth_bp.route('/users',methods=['GET','POST'])
def users():
 if request.method=='POST':
  u=User(username=request.form['username'],email=request.form['email'],role=request.form['role']); u.set_password(request.form['password']); db.session.add(u); db.session.commit()
 return render_template('users.html',users=User.query.all())
