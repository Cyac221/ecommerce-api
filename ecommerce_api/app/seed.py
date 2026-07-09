from app.database import SessionLocal
from app.models import Customer, Category, Product, Order, OrderItem

db = SessionLocal()

categoria1 = Category(name="Electrónica")
categoria2 = Category(name="Ropa")

db.add(categoria1)
db.add(categoria2)
db.commit()

producto1 = Product(name="Laptop", price=3500000, stock=10, category_id=categoria1.id)
producto2 = Product(name="Camiseta", price=45000, stock=50, category_id=categoria2.id)

db.add(producto1)
db.add(producto2)
db.commit()

cliente1 = Customer(name="Carlos Yepes", email="carlos@example.com")

db.add(cliente1)
db.commit()

pedido1 = Order(customer_id=cliente1.id, status="completed")

db.add(pedido1)
db.commit()

item1 = OrderItem(order_id=pedido1.id, product_id=producto1.id, quantity=1, unit_price=producto1.price)
item2 = OrderItem(order_id=pedido1.id, product_id=producto2.id, quantity=2, unit_price=producto2.price)

db.add(item1)
db.add(item2)
db.commit()

db.close()
print("Datos de prueba insertados correctamente.")