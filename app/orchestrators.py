from app.preprocessors import MultilingualProcessor
from app.analyzers import SentimentAnalyzer, TopicModeler, EntityExtractor, Vectorizer
from uuid import uuid4
from app.models import AnalysisResult, NamedEntity
from app.extensions import db
from collections import Counter


class AnalysisOrchestrator:
    def __init__(self):
        self.processor = MultilingualProcessor()
        self.sentiment_analyzer = SentimentAnalyzer()
        self.topic_modeler = TopicModeler()
        self.entity_extractor = EntityExtractor('ru')  # Default ru as per PDF focus
        self.vectorizer = Vectorizer(method='tfidf')  # TF-IDF as per PDF

    def process(self, doc_id: str) -> str:
        from .repositories import TextRepository
        repo = TextRepository()
        doc = repo.get_document(doc_id)
        processed = self.processor.detect_and_preprocess(doc)
        doc.cleaned_text = ' '.join(processed)
        db.session.commit()  # Update doc with cleaned_text
        vectors = self.vectorizer.fit_transform([' '.join(processed)])
        sentiment = self.sentiment_analyzer.analyze(doc.cleaned_text, 'ru')
        self.topic_modeler.fit(vectors)
        topics = self.topic_modeler.predict(vectors)[0].tolist()
        entities = self.entity_extractor.extract(doc.cleaned_text)
        keywords = list(Counter(processed).keys())[:10]  # Top 10 keywords
        word_count = len(processed)

        result = AnalysisResult(
            id=str(uuid4()),
            document_id=doc_id,
            sentiment=sentiment,
            keywords=keywords,
            word_count=word_count
        )
        db.session.add(result)
        for ent in entities:
            ne = NamedEntity(
                text=ent['text'],
                type=ent['type'],
                start=ent['start'],
                end=ent['end'],
                analysis_id=result.id
            )
            db.session.add(ne)
        db.session.commit()
        return result.id