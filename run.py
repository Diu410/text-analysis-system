import os  # Для работы с путями

from app import app, db  # Импортируем app и db

# Регистрируем blueprints здесь, чтобы избежать цикла
from app.blueprints.upload import upload_bp
from app.blueprints.dashboard import dashboard_bp
from app.blueprints.report import report_bp

app.register_blueprint(upload_bp)
app.register_blueprint(dashboard_bp)
app.register_blueprint(report_bp)


# Добавляем root route для редиректа на /upload
@app.route('/')
def index():
    from flask import redirect, url_for
    return redirect(url_for('upload.upload'))


if __name__ == '__main__':
    # Оборачиваем создание таблиц в контекст приложения
    with app.app_context():
        print("Создание таблиц базы данных...")
        db.create_all()
        print("Таблицы успешно созданы.")

    app.run(debug=True)