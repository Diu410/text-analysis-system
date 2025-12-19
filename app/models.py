from app.extensions import db
from datetime import datetime
from enum import Enum

class EntityType(Enum):
    PERSON = 'PERSON'
    PER = 'PER'  # Добавлено для spaCy
    ORGANIZATION = 'ORGANIZATION'
    ORG = 'ORG'  # Добавлено для spaCy
    LOCATION = 'LOCATION'
    LOC = 'LOC'  # Добавлено для spaCy
    GPE = 'GPE'  # Geo-Political Entity для spaCy
    DATE = 'DATE'
    TIME = 'TIME'
    MISC = 'MISC'  # Разное

class ReportFormat(Enum):
    PDF = 'PDF'
    HTML = 'HTML'
    JSON = 'JSON'

class VizType(Enum):
    WORD_CLOUD = 'WORD_CLOUD'
    SENTIMENT_PIE = 'SENTIMENT_PIE'
    TOPIC_BAR = 'TOPIC_BAR'
    ENTITY_TIMELINE = 'ENTITY_TIMELINE'

class TextDocument(db.Model):
    id = db.Column(db.String(36), primary_key=True)
    raw_text = db.Column(db.Text, nullable=False)
    cleaned_text = db.Column(db.Text)
    upload_date = db.Column(db.DateTime, default=datetime.utcnow)
    user_id = db.Column(db.String(36), db.ForeignKey('user.id'))
    tokens = db.relationship('Token', backref='document', lazy=True)

class Token(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    value = db.Column(db.String(255))
    lemma = db.Column(db.String(255))
    pos = db.Column(db.String(50))
    is_stop = db.Column(db.Boolean, default=False)
    document_id = db.Column(db.String(36), db.ForeignKey('text_document.id'))

class AnalysisResult(db.Model):
    id = db.Column(db.String(36), primary_key=True)
    document_id = db.Column(db.String(36), db.ForeignKey('text_document.id'))
    sentiment = db.Column(db.JSON)
    keywords = db.Column(db.JSON)
    entities = db.relationship('NamedEntity', backref='analysis', lazy=True)
    word_count = db.Column(db.Integer)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class NamedEntity(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    text = db.Column(db.String(255))
    type = db.Column(db.Enum(EntityType))
    start = db.Column(db.Integer)
    end = db.Column(db.Integer)
    analysis_id = db.Column(db.String(36), db.ForeignKey('analysis_result.id'))

class Report(db.Model):
    id = db.Column(db.String(36), primary_key=True)
    analysis_id = db.Column(db.String(36), db.ForeignKey('analysis_result.id'))
    format = db.Column(db.Enum(ReportFormat))
    content = db.Column(db.LargeBinary)
    generated_at = db.Column(db.DateTime, default=datetime.utcnow)

class Visualization(db.Model):
    id = db.Column(db.String(36), primary_key=True)
    report_id = db.Column(db.String(36), db.ForeignKey('report.id'))
    type = db.Column(db.Enum(VizType))
    title = db.Column(db.String(255))
    data = db.Column(db.JSON)

class User(db.Model):
    id = db.Column(db.String(36), primary_key=True)