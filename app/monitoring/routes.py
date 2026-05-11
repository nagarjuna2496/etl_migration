import psutil
from flask import Blueprint,render_template
from app.models import JobRun
monitoring_bp=Blueprint('monitoring',__name__,url_prefix='/monitoring')
@monitoring_bp.route('/')
def index(): return render_template('monitoring.html',jobs=JobRun.query.order_by(JobRun.id.desc()).all(),system={'cpu':psutil.cpu_percent(),'memory':psutil.virtual_memory().percent})
