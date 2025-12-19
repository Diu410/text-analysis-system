from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer
from sklearn.decomposition import LatentDirichletAllocation
import spacy
from collections import Counter
import matplotlib

matplotlib.use('Agg')  # Используем non-GUI backend
import matplotlib.pyplot as plt


class Vectorizer:
    def __init__(self, method='tfidf'):
        if method == 'bow':
            self.vectorizer = CountVectorizer()
        else:
            self.vectorizer = TfidfVectorizer()

    def fit_transform(self, docs: list):
        return self.vectorizer.fit_transform(docs)


class SentimentAnalyzer:
    def __init__(self):
        self.vader = SentimentIntensityAnalyzer()
        self.ru_pos_words = ['хороший', 'отличный', 'прекрасный', 'замечательный']
        self.ru_neg_words = ['плохой', 'ужасный', 'отвратительный', 'разочарование']

    def analyze(self, text: str, lang: str) -> dict:
        if lang == 'en':
            scores = self.vader.polarity_scores(text)
            return {'positive': scores['pos'], 'negative': scores['neg'], 'neutral': scores['neu']}
        else:
            words = text.split()
            pos = sum(1 for w in words if w in self.ru_pos_words)
            neg = sum(1 for w in words if w in self.ru_neg_words)
            neu = len(words) - pos - neg
            total = len(words) or 1
            return {'positive': pos / total, 'negative': neg / total, 'neutral': neu / total}


class TopicModeler:
    def __init__(self):
        self.lda = LatentDirichletAllocation(n_components=5)

    def fit(self, vectors):
        self.lda.fit(vectors)

    def predict(self, vector) -> list:
        return self.lda.transform(vector)


class EntityExtractor:
    def __init__(self, lang):
        self.nlp = spacy.load('ru_core_news_sm' if lang == 'ru' else 'en_core_web_sm')

    def extract(self, text: str) -> list:
        doc = self.nlp(text)
        return [{'text': ent.text, 'type': ent.label_, 'start': ent.start_char, 'end': ent.end_char} for ent in
                doc.ents]


class ChartBuilder:
    def build_wordcloud(self, keywords: list) -> bytes:
        from wordcloud import WordCloud
        import io
        wc = WordCloud(width=800, height=400, background_color='white').generate(' '.join(keywords))
        img = io.BytesIO()
        wc.to_image().save(img, format='PNG')
        img.seek(0)
        return img.getvalue()

    def build_sentiment_pie(self, sentiment: dict) -> bytes:
        import io
        labels = list(sentiment.keys())
        sizes = list(sentiment.values())

        fig, ax = plt.subplots(figsize=(8, 6))
        ax.pie(sizes, labels=labels, autopct='%1.1f%%', startangle=90)
        ax.axis('equal')

        img = io.BytesIO()
        plt.savefig(img, format='PNG', bbox_inches='tight')
        plt.close(fig)  # Закрываем figure
        img.seek(0)
        return img.getvalue()

    def build_topic_bar(self, topics: list) -> bytes:
        import io
        fig, ax = plt.subplots(figsize=(10, 6))
        ax.bar(range(len(topics)), topics)
        ax.set_xlabel('Topics')
        ax.set_ylabel('Probability')
        ax.set_title('Topic Distribution')

        img = io.BytesIO()
        plt.savefig(img, format='PNG', bbox_inches='tight')
        plt.close(fig)  # Закрываем figure
        img.seek(0)
        return img.getvalue()