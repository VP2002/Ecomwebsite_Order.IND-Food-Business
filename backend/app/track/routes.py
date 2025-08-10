from flask import Blueprint, Response, render_template, current_app
from kafka import KafkaConsumer
import json

track_bp = Blueprint('track', __name__, url_prefix='/track')

@track_bp.route('/stream/<int:order_id>')
def stream(order_id):
    consumer = KafkaConsumer(
        'order_tracking',
        bootstrap_servers=current_app.config.get('KAFKA_BOOTSTRAP', 'localhost:9092'),
        auto_offset_reset='earliest',
        value_deserializer=lambda m: json.loads(m.decode('utf-8'))
    )
    def event_stream():
        for msg in consumer:
            data = msg.value
            yield f"data: {json.dumps(data)}\n\n"
    return Response(event_stream(), mimetype='text/event-stream')

@track_bp.route('/map/<int:order_id>')
def map_view(order_id):
    return render_template('track_map.html', order_id=order_id)
