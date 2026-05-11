from flask import Blueprint, render_template
from app.models import DBConnection, Pipeline, JobRun

dashboard_bp = Blueprint('dashboard', __name__)


@dashboard_bp.route('/')
def index():
    stats = {
        'connections': DBConnection.query.count(),
        'pipelines': Pipeline.query.count(),
        'jobs': JobRun.query.count(),
        'success': JobRun.query.filter_by(status='success').count(),
    }
    return render_template('dashboard.html', stats=stats)


@dashboard_bp.route('/about')
def about():
    return render_template('about.html')


@dashboard_bp.route('/docs')
def docs():
    return render_template('documentation.html')


@dashboard_bp.route('/api-management')
def api_management():
    return render_template('api_management.html')


@dashboard_bp.route('/error-center')
def error_center():
    return render_template('error_center.html')


@dashboard_bp.route('/reconciliation')
def reconciliation():
    return render_template('reconciliation.html')


@dashboard_bp.route('/performance')
def performance():
    return render_template('performance.html')


@dashboard_bp.route('/environments')
def environments():
    return render_template('environments.html')


@dashboard_bp.route('/deployments')
def deployments():
    return render_template('deployments.html')
