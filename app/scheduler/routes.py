from flask import Blueprint,render_template
scheduler_bp=Blueprint('scheduler',__name__,url_prefix='/scheduler')
@scheduler_bp.route('/')
def index(): return render_template('scheduler.html')
