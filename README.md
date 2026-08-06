ñ# NOMA — Premium Dog Store

Una tienda online para perros con una experiencia editorial, cálida y funcional. NOMA se construyó como una base realista para un ecommerce de catálogo: modular, persistente y fácil de extender.

## Características

- Catálogo de 36 productos y 12 categorías, sembrado automáticamente.
- Búsqueda, filtros por categoría y orden por precio/recencia.
- Detalle de producto, productos relacionados y etiquetas comerciales.
- Carrito persistente por sesión, edición de cantidades, vaciado y checkout sin pasarela.
- Páginas de marca, contacto, journal, artículo y 404 personalizada.
- UI responsive con modo oscuro, transiciones, loader, scroll suave y botón superior.

## Stack y arquitectura

Python, Flask, Flask-SQLAlchemy, SQLite, Jinja2, CSS y JavaScript vanilla. La aplicación usa blueprints para separar catálogo y carrito; los modelos viven en `models/`, la carga inicial en `services/` y las vistas en `templates/`.

## Instalación

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Abre `http://127.0.0.1:5000`. La primera ejecución crea `database/dogstore.db` y carga el catálogo de muestra.

## Estructura

```text
app.py                 # factoría Flask y bootstrap
models/                # SQLAlchemy: Category, Product, CartItem
routes/                # blueprints de tienda y carrito
services/seed.py       # datos iniciales
templates/             # vistas Jinja reutilizables
static/                # estilos y comportamiento de interfaz
database/dogstore.db   # creado al ejecutar
```

## Próximas mejoras

Autenticación, imágenes locales/Cloudinary, pagos, inventario transaccional, panel administrativo y migraciones con Alembic.

## Licencia

MIT. Las imágenes de demostración se cargan desde Unsplash.
