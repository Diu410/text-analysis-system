import spacy
import re
from stop_words import get_stop_words

class LanguageDetector:
    def detect(self, text: str) -> str:
        # Simple detector: check for Cyrillic
        if re.search(r'[а-яА-Я]', text):
            return 'ru'
        return 'en'

class TextPreprocessor:
    def clean(self, text: str) -> str:
        text = re.sub(r'[^\w\s]', '', text.lower())
        return text

    def tokenize(self, text: str) -> list:
        raise NotImplementedError

    def remove_stopwords(self, tokens: list) -> list:
        stop_words = get_stop_words(self.lang)
        return [t for t in tokens if t not in stop_words]

    def lemmatize(self, tokens: list) -> list:
        raise NotImplementedError

class SpacyPreprocessor(TextPreprocessor):
    def __init__(self, model_name):
        self.nlp = spacy.load(model_name)

    def tokenize(self, text: str) -> list:
        doc = self.nlp(text)
        return [token.text for token in doc]

    def lemmatize(self, tokens: list) -> list:
        doc = self.nlp(' '.join(tokens))
        return [token.lemma_ for token in doc]

class SpacyRuPreprocessor(SpacyPreprocessor):
    def __init__(self):
        super().__init__('ru_core_news_sm')
        self.lang = 'russian'

class SpacyEnPreprocessor(SpacyPreprocessor):
    def __init__(self):
        super().__init__('en_core_web_sm')
        self.lang = 'english'

class MultilingualProcessor:
    def __init__(self):
        self.detector = LanguageDetector()
        self.preprocessors = {
            'ru': SpacyRuPreprocessor(),
            'en': SpacyEnPreprocessor()
        }

    def get_preprocessor(self, lang: str):
        return self.preprocessors.get(lang, self.preprocessors['en'])

    def detect_and_preprocess(self, doc: 'TextDocument') -> 'ProcessedText':
        lang = self.detector.detect(doc.raw_text)
        preprocessor = self.get_preprocessor(lang)
        cleaned = preprocessor.clean(doc.raw_text)
        tokens = preprocessor.tokenize(cleaned)
        no_stop = preprocessor.remove_stopwords(tokens)
        lemmatized = preprocessor.lemmatize(no_stop)
        # Save to ProcessedText (implement in repo)
        return lemmatized  # Simplified