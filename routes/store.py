from flask import Blueprint, render_template, request
from models import Category, Product
store_bp = Blueprint("store", __name__)

@store_bp.route("/")
def index():
    return render_template("index.html", featured=Product.query.filter_by(featured=True).limit(4).all(), newest=Product.query.filter_by(is_new=True).limit(4).all(), categories=Category.query.limit(6).all())

@store_bp.route("/productos")
def products():
    query, search = Product.query, request.args.get("q", "").strip()
    category_slug, order = request.args.get("categoria", ""), request.args.get("orden", "recent")
    if search: query = query.filter(Product.name.ilike(f"%{search}%"))
    if category_slug: query = query.join(Category).filter(Category.slug == category_slug)
    if order == "price_asc": query = query.order_by(Product.price.asc())
    elif order == "price_desc": query = query.order_by(Product.price.desc())
    else: query = query.order_by(Product.created_at.desc())
    return render_template("productos.html", products=query.all(), categories=Category.query.all(), search=search, selected_category=category_slug, order=order)

@store_bp.route("/producto/<int:product_id>")
def product_detail(product_id):
    product = Product.query.get_or_404(product_id)
    return render_template("producto.html", product=product, related=Product.query.filter(Product.category_id == product.category_id, Product.id != product.id).limit(4).all())

@store_bp.route("/categoria/<slug>")
def category(slug):
    category = Category.query.filter_by(slug=slug).first_or_404()
    return render_template("categorias.html", category=category, categories=Category.query.all())

@store_bp.route("/nosotros")
def about(): return render_template("nosotros.html")
@store_bp.route("/contacto")
def contact(): return render_template("contacto.html")
@store_bp.route("/blog")
def blog(): return render_template("blog.html")
@store_bp.route("/blog/<slug>")
def article(slug): return render_template("articulo.html", slug=slug)
