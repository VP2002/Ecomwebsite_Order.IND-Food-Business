from flask import Blueprint, render_template
from app.models import Restaurant
from flask import render_template
from app.models import Restaurant, MenuItem

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def home():
    all_restaurants = Restaurant.query.all()
    popular_restaurants = Restaurant.query.limit(3).all()

    trending_offers = [
        {
            "title": "Flat 30% Off on First Order",
            "description": "Valid for new users only. Minimum order ₹199.",
            "promo_code": "NEW30",
            "image": "/static/images/offer1.jpg",
            "link": "/"
        },
        {
            "title": "Buy 1 Get 1 Free Pizza",
            "description": "Applicable on selected outlets. Limited time offer!",
            "promo_code": "PIZZA1FREE1",
            "image": "/static/images/offer2.jpg",
            "link": "/"
        },
        {
            "title": "Free Delivery Today",
            "description": "Order from any restaurant and pay ₹0 delivery charges.",
            "promo_code": "FREEDAY",
            "image": "/static/images/offer3.jpg",
            "link": "/"
        },
        {
            "title": "20% Cashback via UPI",
            "description": "Get up to ₹100 cashback on UPI payments.",
            "promo_code": "UPICASH20",
            "image": "/static/images/offer4.jpg",
            "link": "/"
        },
        {
            "title": "₹150 Off on Orders Above ₹499",
            "description": "Valid for all users. Apply at checkout.",
            "promo_code": "BIGMEAL150",
            "image": "/static/images/offer5.jpg",
            "link": "/"
        },
        {
            "title": "Refer & Earn ₹100",
            "description": "Invite friends and get ₹100 wallet cash on their first order.",
            "promo_code": "REFER100",
            "image": "/static/images/offer6.jpg",
            "link": "/"
        }
    ]

    return render_template(
        'home.html',
        all_restaurants=all_restaurants,
        popular_restaurants=popular_restaurants,
        trending_offers=trending_offers
    )



@main_bp.route('/restaurant/<int:restaurant_id>')
def restaurant_menu(restaurant_id):
    restaurant = Restaurant.query.get_or_404(restaurant_id)
    menu_items = MenuItem.query.filter_by(restaurant_id=restaurant.id).limit(6).all()
    return render_template('restaurant_menu.html', restaurant=restaurant, menu_items=menu_items)


from flask import Blueprint, session, redirect, url_for, request, render_template, flash
from app.models import MenuItem

cart_bp = Blueprint('cart', __name__)

@cart_bp.route('/add_to_cart/<int:item_id>', methods=['POST'])
def add_to_cart(item_id):
    cart = session.get('cart', {})

    if str(item_id) in cart:
        cart[str(item_id)] += 1
    else:
        cart[str(item_id)] = 1

    session['cart'] = cart
    flash("Item added to cart!")
    return redirect(request.referrer)

@cart_bp.route('/cart')
def view_cart():
    cart = session.get('cart', {})
    items = []
    total = 0

    for item_id, quantity in cart.items():
        item = MenuItem.query.get(int(item_id))
        if item:
            item.quantity = quantity
            item.subtotal = item.price * quantity
            total += item.subtotal
            items.append(item)

    return render_template('cart.html', items=items, total=total)

@cart_bp.route('/remove_from_cart/<int:item_id>', methods=['POST'])
def remove_from_cart(item_id):
    cart = session.get('cart', {})
    cart.pop(str(item_id), None)
    session['cart'] = cart
    flash("Item removed from cart.")
    return redirect(url_for('cart.view_cart'))


