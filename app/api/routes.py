from flask import Blueprint,jsonify,request
from flask_jwt_extended import create_access_token,jwt_required
from app.models import User,DBConnection,Pipeline,JobRun,ValidationReport
api_bp=Blueprint('api',__name__)
@api_bp.get('/docs')
def docs(): return jsonify({'openapi':'3.0.0','paths':['/api/auth/login','/api/connections','/api/pipelines','/api/jobs','/api/reports','/api/validation']})
@api_bp.post('/auth/login')
def login():
 d=request.get_json(force=True); u=User.query.filter_by(username=d.get('username')).first()
 if u and u.check_password(d.get('password','')): return jsonify({'access_token':create_access_token(identity=u.username)})
 return jsonify({'error':'invalid credentials'}),401
@api_bp.get('/connections')
@jwt_required(optional=True)
def c():
 p=int(request.args.get('page',1)); n=int(request.args.get('per_page',10)); q=DBConnection.query.paginate(page=p,per_page=n,error_out=False)
 return jsonify({'items':[{'id':i.id,'name':i.name,'db_type':i.db_type} for i in q.items],'total':q.total})
@api_bp.get('/pipelines')
@jwt_required(optional=True)
def p(): return jsonify({'items':[{'id':i.id,'name':i.name,'mode':i.mode} for i in Pipeline.query.all()]})
@api_bp.get('/jobs')
@jwt_required(optional=True)
def j():
 s=request.args.get('status'); q=JobRun.query.filter_by(status=s) if s else JobRun.query
 return jsonify({'items':[{'id':i.id,'status':i.status,'progress':i.progress} for i in q.all()]})
@api_bp.get('/reports')
@jwt_required(optional=True)
def r(): return jsonify({'items':[{'id':i.id,'job_id':i.job_id} for i in ValidationReport.query.all()]})
@api_bp.get('/validation')
@jwt_required(optional=True)
def v(): return jsonify({'checks':['row_count','checksum','duplicates','aggregate','null','referential_integrity']})
