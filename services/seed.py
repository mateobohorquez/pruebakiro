from models import db, Category, Product
CATEGORIES = [("Alimentos","Nutrición honesta para cada etapa.","alimentos"),("Snacks","Pequeñas recompensas, grandes momentos.","snacks"),("Juguetes","Juego inteligente para perros felices.","juguetes"),("Correas","Paseos con diseño y seguridad.","correas"),("Collares","Identidad, confort y estilo.","collares"),("Camas","Descanso digno de su lugar favorito.","camas"),("Ropa","Capas funcionales para cada aventura.","ropa"),("Higiene","Cuidado diario de alto nivel.","higiene"),("Accesorios","Detalles que simplifican sus días.","accesorios"),("Salud","Bienestar diseñado para durar.","salud"),("Entrenamiento","Aprender también puede ser un juego.","entrenamiento"),("Premium","Selección extraordinaria, sin concesiones.","premium")]
NAMES=["Nórdico","Oat","Terra","Luma","Milo","Atlas","Senda","Bruma","Olive","Pampa","Nube","Marea"]
ITEMS=["Bowl elevado","Arnés ergonómico","Juguete de olfato","Cama cloud","Snack funcional","Correa urbana","Champú botánico","Impermeable","Pelota natural","Suplemento daily","Clicker suave","Bandana de lino"]
IMAGES=["https://images.unsplash.com/photo-1587300003388-59208cc962cb?auto=format&fit=crop&w=900&q=85","https://images.unsplash.com/photo-1558788353-f76d92427f16?auto=format&fit=crop&w=900&q=85","https://images.unsplash.com/photo-1537151608828-ea2b11777ee8?auto=format&fit=crop&w=900&q=85","https://images.unsplash.com/photo-1583511655857-d19b40a7a54e?auto=format&fit=crop&w=900&q=85","https://images.unsplash.com/photo-1517849845537-4d257902454a?auto=format&fit=crop&w=900&q=85","https://images.unsplash.com/photo-1543466835-00a7907e9de1?auto=format&fit=crop&w=900&q=85"]
def seed_database():
    if Product.query.first(): return
    categories=[]
    for name,description,slug in CATEGORIES:
        category=Category(name=name,description=description,slug=slug); categories.append(category); db.session.add(category)
    db.session.flush()
    for index in range(36):
        price=round(18+(index*7.75)%115,2); discount=15 if index%4==0 else (10 if index%7==0 else 0)
        db.session.add(Product(name=f"{NAMES[index%12]} {ITEMS[index%12]}",description="Diseñado para acompañar su vida cotidiana con materiales conscientes, confort real y una estética serena.",price=price,previous_price=round(price/(1-discount/100),2) if discount else None,category=categories[index%12],stock=4+(index*3)%28,image=IMAGES[index%6],featured=index%5==0,is_new=index%3==0,premium=index%4==0,discount=discount,rating=round(4.5+(index%5)/10,1)))
    db.session.commit()
