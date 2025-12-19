from flask import Flask
from config import Config
from app.extensions import db

app = Flask(__name__)
app.config.from_object(Config)

# Инициализируем db с app
db.init_app(app)


# Создаём celery
def make_celery(app):
    from celery import Celery
    celery_instance = Celery(
        app.import_name,
        backend=app.config.get('CELERY_RESULT_BACKEND'),
        broker=app.config.get('CELERY_BROKER_URL'),
        include=['app.blueprints.upload']
    )
    celery_instance.conf.update(app.config)

    class ContextTask(celery_instance.Task):
        def __call__(self, *args, **kwargs):
            with app.app_context():
                return self.run(*args, **kwargs)

    celery_instance.Task = ContextTask
    return celery_instance


celery = make_celery(app)

# Импортируем модели ПОСЛЕ инициализации
from app import models