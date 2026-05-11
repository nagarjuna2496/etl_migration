from flask import Blueprint,render_template,request,redirect,url_for,flash
from app.models import DBConnection
from app.extensions import db
from app.security import encrypt_secret
from app.db_connectors import ConnectorFactory
connections_bp=Blueprint('connections',__name__,url_prefix='/connections')
@connections_bp.route('/',methods=['GET','POST'])
def index():
 if request.method=='POST':
  c=DBConnection(name=request.form['name'],db_type=request.form['db_type'],host=request.form['host'],port=int(request.form.get('port') or 0),username=request.form['username'],password_encrypted=encrypt_secret(request.form['password']),database_name=request.form['database_name']); db.session.add(c); db.session.commit(); return redirect(url_for('connections.index'))
 return render_template('connections.html',items=DBConnection.query.all())
@connections_bp.get('/test/<int:conn_id>')
def test(conn_id):
 c=DBConnection.query.get_or_404(conn_id); ok,m=ConnectorFactory.test_connection(c); flash(m,'success' if ok else 'danger'); return redirect(url_for('connections.index'))
@connections_bp.post('/delete/<int:conn_id>')
def delete(conn_id):
 c=DBConnection.query.get_or_404(conn_id); db.session.delete(c); db.session.commit(); return redirect(url_for('connections.index'))
