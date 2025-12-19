# app/tasks.py
from .__init__ import celery, db
from .orchestrators import AnalysisOrchestrator

@celery.task(name='app.tasks.analyze') # Явное имя помогает избежать путаницы
def analyze(doc_id):
    # Важно: импорт внутри функции, чтобы избежать проблем с контекстом
    orch = AnalysisOrchestrator()
    return orch.process(doc_id)