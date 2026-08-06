# Contexto del proyecto NOMA

## Propósito

NOMA es un ecommerce premium de productos para perros. Prioriza una experiencia visual editorial y serena, sin sacrificar un flujo de compra funcional. El idioma de interfaz es español y el mercado de referencia es México.

## Arquitectura

`app.py` usa una factoría Flask que inicializa SQLite y registra blueprints. `routes/store.py` contiene navegación y catálogo; `routes/cart.py` gestiona el carrito por `session_key`. Los modelos SQLAlchemy están en `models/catalog.py`. `services/seed.py` inserta categorías y 36 productos solo si la tabla Product está vacía.

## Datos y flujo

Category tiene muchos Product. CartItem referencia Product y se aísla por una clave UUID de sesión. El visitante navega inicio → catálogo/categoría → detalle → añadir → carrito → checkout. La confirmación borra los renglones del carrito y muestra un flash de éxito.

## Diseño

Paleta: tinta `#17211d`, papel `#f7f5ef`, lima `#d8ff62`, salvia `#dce4d7`. La tipografía de display es Fraunces y el cuerpo usa DM Sans. El sistema usa tarjetas limpias, bordes sutiles, espacio generoso, fotografías y una barra fija con glassmorphism. `style.css` contiene la base; `responsive.css` debe enlazarse si se desean reglas móviles separadas (actualmente se puede enlazar en `base.html`).

## Convenciones

Las rutas nombradas se generan con `url_for`; variables y modelos siguen `snake_case` y clases `PascalCase`. Mantener la lógica fuera de templates y reutilizar `_card.html` para las tarjetas. Todas las cifras de precios son `float` por simplicidad del demo; migrar a `Numeric(10,2)` antes de pagos reales.

## Extensión

Para una página: agrega una función al blueprint, una plantilla que extienda `base.html` y un enlace de navegación cuando corresponda. Para un modelo: decláralo en `models/`, ejecútalo en una migración futura y evita depender de `create_all` en producción. Para PostgreSQL, configura `SQLALCHEMY_DATABASE_URI`, instala `psycopg` y adopta Flask-Migrate/Alembic antes del despliegue.

## Pendientes de producción

Reemplazar SECRET_KEY por variable de entorno, cargar imágenes propias, añadir CSRF, validación de formularios, pagos, pruebas automatizadas, emails transaccionales, SEO estructurado y control de stock atómico.
