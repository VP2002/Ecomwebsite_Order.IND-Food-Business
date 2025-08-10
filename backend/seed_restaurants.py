# backend/seed_restaurants.py

from app import create_app, db
from app.models import Restaurant

app = create_app()

with app.app_context():
    db.drop_all()
    db.create_all()

    restaurants = [
        Restaurant(name='Pizza Roma', description='Authentic Italian Pizza', image='/static/images/pizza_roma.jpg'),
        Restaurant(name='Bombay Tadka', description='Spicy Mumbai Street Food', image='/static/images/bombay_tadka.jpg'),
        Restaurant(name='Hyderabadi Hub', description='Delicious Biryani and Kebabs', image='/static/images/hyderabadi_hub.jpg'),
        Restaurant(name='Goa Shack', description='Seafood and Beach Vibes', image='/static/images/goa_shack.jpg'),
        Restaurant(name='Tandoori Flames', description='North Indian Grill', image='/static/images/tandoori_flames.jpg'),
        Restaurant(name='Spicy Sichuan', description='Fiery Chinese Cuisine', image='/static/images/spicy_sichuan.jpg'),
    ]

    db.session.bulk_save_objects(restaurants)
    db.session.commit()
    print("✅ Restaurants seeded successfully.")
