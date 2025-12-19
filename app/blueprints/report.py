from flask import Blueprint, send_file, render_template
from app.repositories import TextRepository
from app.analyzers import ChartBuilder
from io import BytesIO
import base64

report_bp = Blueprint('report', __name__)


@report_bp.route('/report/<analysis_id>')
def report(analysis_id):
    repo = TextRepository()
    result = repo.get_analysis(analysis_id)

    if not result:
        return "Analysis not found", 404

    builder = ChartBuilder()

    # Генерируем графики
    try:
        wordcloud_bytes = builder.build_wordcloud(result.keywords)
        wordcloud = base64.b64encode(wordcloud_bytes).decode('utf-8')
    except:
        wordcloud = None

    try:
        sentiment_pie_bytes = builder.build_sentiment_pie(result.sentiment)
        sentiment_pie = base64.b64encode(sentiment_pie_bytes).decode('utf-8')
    except:
        sentiment_pie = None

    return render_template('report.html',
                           result=result,
                           wordcloud=wordcloud,
                           sentiment_pie=sentiment_pie)


@report_bp.route('/chart/<chart_type>/<analysis_id>')
def chart(chart_type, analysis_id):
    repo = TextRepository()
    result = repo.get_analysis(analysis_id)
    builder = ChartBuilder()

    if chart_type == 'wordcloud':
        img_bytes = builder.build_wordcloud(result.keywords)
    elif chart_type == 'sentiment_pie':
        img_bytes = builder.build_sentiment_pie(result.sentiment)
    elif chart_type == 'topic_bar':
        img_bytes = builder.build_topic_bar(result.topics) if hasattr(result, 'topics') else b''
    else:
        return 'Invalid chart type', 400

    return send_file(BytesIO(img_bytes), mimetype='image/png')