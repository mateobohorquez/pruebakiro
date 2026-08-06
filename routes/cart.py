from uuid import uuid4
from flask import Blueprint, redirect, render_template, request, session, url_for, flash
from models import db, CartItem, Product
cart_bp = Blueprint("cart", __name__)
def cart_key():
    if "cart_key" not in session: session["cart_key"] = str(uuid4())
    return session["cart_key"]
def items(): return CartItem.query.filter_by(session_key=cart_key()).all()
@cart_bp.route("/carrito")
def cart():
    cart_items = items()
    return render_template("carrito.html", items=cart_items, total=sum(item.product.price * item.quantity for item in cart_items))
@cart_bp.route("/carrito/agregar/<int:product_id>", methods=["POST"])
def add(product_id):
    Product.query.get_or_404(product_id); item = CartItem.query.filter_by(session_key=cart_key(), product_id=product_id).first()
    if item: item.quantity += 1
    else: db.session.add(CartItem(session_key=cart_key(), product_id=product_id))
    db.session.commit(); flash("Añadido a tu carrito.", "success"); return redirect(request.referrer or url_for("cart.cart"))
@cart_bp.route("/carrito/actualizar/<int:item_id>", methods=["POST"])
def update(item_id):
    item = CartItem.query.filter_by(id=item_id, session_key=cart_key()).first_or_404(); item.quantity = max(1, int(request.form.get("quantity", 1))); db.session.commit(); return redirect(url_for("cart.cart"))
@cart_bp.route("/carrito/eliminar/<int:item_id>", methods=["POST"])
def remove(item_id):
    item = CartItem.query.filter_by(id=item_id, session_key=cart_key()).first_or_404(); db.session.delete(item); db.session.commit(); return redirect(url_for("cart.cart"))
@cart_bp.route("/carrito/vaciar", methods=["POST"])
def clear(): CartItem.query.filter_by(session_key=cart_key()).delete(); db.session.commit(); return redirect(url_for("cart.cart"))
@cart_bp.route("/checkout", methods=["GET", "POST"])
def checkout():
    cart_items = items()
    if request.method == "POST" and cart_items:
        CartItem.query.filter_by(session_key=cart_key()).delete(); db.session.commit(); flash("Compra realizada exitosamente.", "success"); return redirect(url_for("store.index"))
    return render_template("checkout.html", items=cart_items, total=sum(item.product.price * item.quantity for item in cart_items))
