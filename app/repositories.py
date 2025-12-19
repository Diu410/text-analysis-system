from app.extensions import db
from app.models import TextDocument, AnalysisResult

class TextRepository:
    def save_document(self, doc: TextDocument):
        db.session.add(doc)
        db.session.commit()

    def get_document(self, doc_id: str) -> TextDocument:
        return TextDocument.query.get(doc_id)

    def save_analysis(self, result: AnalysisResult):
        db.session.add(result)
        db.session.commit()

    def get_analysis(self, analysis_id: str) -> AnalysisResult:
        return AnalysisResult.query.get(analysis_id)

    # Add more for reports, etc.