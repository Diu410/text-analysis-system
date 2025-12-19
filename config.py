import os


class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'you-will-never-guess'
    # Обязательный параметр для SQLAlchemy
    SQLALCHEMY_DATABASE_URI = 'sqlite:///text_analysis.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Ваши настройки Celery
    CELERY_BROKER_URL = 'redis://localhost:6379/0'
    CELERY_RESULT_BACKEND = 'redis://localhost:6379/0'