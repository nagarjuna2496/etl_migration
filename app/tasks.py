from .extensions import celery,db
from .models import JobRun,Pipeline
@celery.task(bind=True,max_retries=3)
def run_pipeline_task(self,pipeline_id):
 j=JobRun(pipeline_id=pipeline_id,status='running',progress=10); db.session.add(j); db.session.commit()
 try:
  if not Pipeline.query.get(pipeline_id): raise ValueError('Pipeline not found')
  j.progress=70; db.session.commit(); j.status='success'; j.progress=100; j.logs='Pipeline completed'; db.session.commit(); return {'job_id':j.id,'status':'success'}
 except Exception as e:
  j.status='failed'; j.logs=str(e); db.session.commit(); raise self.retry(exc=e,countdown=10)
