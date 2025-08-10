from kafka import KafkaProducer
import csv
import json
import time

producer = KafkaProducer(
    bootstrap_servers='localhost:9092',
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

with open('tracking_path.csv', 'r') as file:
    reader = csv.DictReader(file)
    for row in reader:
        print(f"👉 Read row: {row}")
        try:
            data = {
                'lat': float(row['lat']),
                'lng': float(row['lng']),
                'sequence': int(row['sequence'])
            }
            producer.send('order_tracking', value=data)
            print(f"✅ Sent: {data}")
        except Exception as e:
            print(f"❌ Error with row: {e}")
        time.sleep(1)
