from flask import Blueprint,render_template,request,redirect,url_for
from app.models import Pipeline,DBConnection
from app.extensions import db
from app.tasks import run_pipeline_task
pipelines_bp=Blueprint('pipelines',__name__,url_prefix='/pipelines')
@pipelines_bp.route('/',methods=['GET','POST'])
def index():
 if request.method=='POST':
  p=Pipeline(name=request.form['name'],source_connection_id=int(request.form['source_connection_id']),target_connection_id=int(request.form['target_connection_id']),mode=request.form['mode'],tables_json=request.form.get('tables_json','[]'),mappings_json=request.form.get('mappings_json','{}')); db.session.add(p); db.session.commit(); return redirect(url_for('pipelines.index'))
 return render_template('pipelines.html',pipelines=Pipeline.query.all(),conns=DBConnection.query.all())
@pipelines_bp.post('/run/<int:pipeline_id>')
def run(pipeline_id): run_pipeline_task.delay(pipeline_id); return redirect(url_for('monitoring.index'))
