from ..models import TextDocument
from flask import Blueprint, send_file, render_template
from app.repositories import TextRepository
from app.analyzers import ChartBuilder
from io import BytesIO

# ... остальной код без изменений

dashboard_bp = Blueprint('dashboard', __name__)

@dashboard_bp.route('/dashboard/<user_id>')
def dashboard(user_id):
    docs = TextDocument.query.filter_by(user_id=user_id).all()
    return render_template('dashboard.html', docs=docs)