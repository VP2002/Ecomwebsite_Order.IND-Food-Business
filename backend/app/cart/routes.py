from flask import Blueprint, session, redirect, url_for, request, render_template, flash
from app.models import MenuItem
from datetime import datetime
from flask_login import current_user
from app.models import Order, OrderItem, MenuItem, User
from app import db
from app.models import Order
from datetime import datetime


cart_bp = Blueprint('cart', __name__, url_prefix='/cart')

@cart_bp.route('/')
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

@cart_bp.route('/add_to_cart/<int:item_id>/<int:quantity>', methods=['POST'])
def add_to_cart(item_id, quantity):
    cart = session.get('cart', {})
    cart[str(item_id)] = cart.get(str(item_id), 0) + quantity
    session['cart'] = cart
    flash("Item added to cart!")
    return redirect(request.referrer or url_for('main.home'))

@cart_bp.route('/remove_from_cart/<int:item_id>', methods=['POST'])
def remove_from_cart(item_id):
    cart = session.get('cart', {})
    cart.pop(str(item_id), None)
    session['cart'] = cart
    flash("Item removed from cart.")
    return redirect(url_for('cart.view_cart'))


@cart_bp.route('/place_order', methods=['POST'])
def place_order():
    if not current_user.is_authenticated:
        flash("Please login to place order.")
        return redirect(url_for('auth.login'))

    address = request.form.get('address')
    payment_method = request.form.get('payment_method')
    cart = session.get('cart', {})
    if not cart:
        flash("Cart is empty.")
        return redirect(url_for('cart.view_cart'))

    total = 0
    order = Order(user_id=current_user.id, address=address, payment_method=payment_method, total=0)
    db.session.add(order)
    db.session.flush()  # to get order.id

    for item_id, qty in cart.items():
        menu = MenuItem.query.get(int(item_id))
        if menu:
            subtotal = menu.price * qty
            total += subtotal
            order_item = OrderItem(order_id=order.id, menu_item_id=menu.id, quantity=qty, price=menu.price)
            db.session.add(order_item)

    order.total = total
    db.session.commit()

    session.pop('cart', None)
    flash("Order placed successfully!")
    return render_template('order_success.html', order=order, items=order.items, total=total)

@cart_bp.route('/cancel_order/<int:order_id>', methods=['POST'])
def cancel_order(order_id):
    order = Order.query.get_or_404(order_id)
    order.status = 'Cancelled'
    db.session.commit()
    flash(f"Order #{order_id} has been cancelled.")
    return redirect(url_for('main.home'))

  