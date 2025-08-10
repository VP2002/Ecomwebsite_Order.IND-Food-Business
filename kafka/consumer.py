from kafka import KafkaConsumer
import json

# Create Kafka Consumer
consumer = KafkaConsumer(
    'order_tracking',  # Topic name
    bootstrap_servers='localhost:9092',
    value_deserializer=lambda m: json.loads(m.decode('utf-8')),
    auto_offset_reset='earliest',
    enable_auto_commit=True,
    group_id='order-tracking-group'
)

print("📡 Kafka Consumer started. Listening to 'order_tracking' topic...\n")

# Start consuming messages
for message in consumer:
    data = message.value
    print(f"📍 Received location: {data}")
