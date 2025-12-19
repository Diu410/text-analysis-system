from flask import Blueprint, render_template, request, redirect, url_for, jsonify
from uuid import uuid4
from app.models import TextDocument
from app.repositories import TextRepository
from app import app, celery

upload_bp = Blueprint('upload', __name__)

@upload_bp.route('/upload', methods=['GET', 'POST'])
def upload():
    if request.method == 'POST':
        text = request.form['text']
        doc = TextDocument(id=str(uuid4()), raw_text=text, user_id='dummy_user')
        repo = TextRepository()
        repo.save_document(doc)
        task = analyze.delay(doc.id)
        return render_template('upload.html', task_id=task.id)
    return render_template('upload.html')

@upload_bp.route('/status/<task_id>')
def status(task_id):
    task = analyze.AsyncResult(task_id)
    if task.state == 'PENDING':
        response = {'status': 'PENDING'}
    elif task.state != 'FAILURE':
        response = {'status': task.state, 'result_id': task.result if task.state == 'SUCCESS' else None}
    else:
        response = {'status': 'FAILURE'}
    return jsonify(response)

@celery.task(name='app.tasks.analyze')
def analyze(doc_id):
    from app import app
    with app.app_context():
        from app.orchestrators import AnalysisOrchestrator
        orch = AnalysisOrchestrator()
        return orch.process(doc_id)