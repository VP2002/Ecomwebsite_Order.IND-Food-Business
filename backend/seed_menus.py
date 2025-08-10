from app import create_app, db
from app.models import Restaurant, MenuItem

app = create_app()

with app.app_context():
    # Optional: Clear existing menu items
    MenuItem.query.delete()
    
    restaurants = Restaurant.query.all()

    if not restaurants:
        print("⚠️ No restaurants found. Please seed restaurants first.")
    else:
        menus = []
        for rest in restaurants:
            menus += [
                MenuItem(name="Veg Biryani", price=220, description="Delicious spicy rice", image="veg_biryani.jpg", restaurant_id=rest.id),
                MenuItem(name="Paneer Tikka", price=180, description="Grilled paneer cubes", image="paneer_tikka.jpg", restaurant_id=rest.id),
                MenuItem(name="Butter Naan", price=40, description="Soft buttery naan", image="butter_naan.jpg", restaurant_id=rest.id),
                MenuItem(name="Chicken Curry", price=250, description="Rich chicken gravy", image="chicken_curry.jpg", restaurant_id=rest.id),
                MenuItem(name="Gulab Jamun", price=90, description="Sweet dessert", image="gulab_jamun.jpg", restaurant_id=rest.id),
                MenuItem(name="Cold Coffee", price=120, description="Chilled coffee delight", image="cold_coffee.jpg", restaurant_id=rest.id)
            ]

        db.session.bulk_save_objects(menus)
        db.session.commit()
        print("✅ 6 Menus added for each restaurant successfully!")
