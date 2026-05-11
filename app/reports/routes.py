import csv,io
from flask import Blueprint,render_template,send_file
from app.models import ValidationReport
reports_bp=Blueprint('reports',__name__,url_prefix='/reports')
@reports_bp.route('/')
def index(): return render_template('reports.html',reports=ValidationReport.query.all())
@reports_bp.route('/csv')
def csv_export():
 s=io.StringIO(); w=csv.writer(s); w.writerow(['id','job_id','report_json','created_at'])
 for r in ValidationReport.query.all(): w.writerow([r.id,r.job_id,r.report_json,r.created_at])
 return send_file(io.BytesIO(s.getvalue().encode()),mimetype='text/csv',download_name='validation_reports.csv',as_attachment=True)
