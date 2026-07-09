from fastapi import FastAPI, Depends, HTTPException

from app.database import Base, engine, get_db
from app import models

from typing import List
from sqlalchemy.orm import Session

from app.models import Product, Customer, Order, OrderItem
from app.schemas import ProductOut, ProductCreate, OrderCreate, OrderOut

Base.metadata.create_all(bind=engine)

app = FastAPI(title = 'Ecommerce API', version = '0.1.0')

@app.get("/")
def read_root():
    return {"status":"ok",
            "ecommerce":"Ecommerce api funcionando"}

@app.get("/products", response_model = List[ProductOut])
def list_products(db:Session = Depends(get_db)):
    return db.query(Product).all()

@app.get("/products/{product_id}",response_model = ProductOut)
def get_product(product_id:int, db:Session = Depends(get_db)):
    producto = db.query(Product).filter(Product.id == product_id).first()

    if producto is None:
        raise HTTPException(status_code = 404, detail = "Producto no encontrado")
    return producto

@app.post("/products",response_model = ProductOut, status_code = 201)
def create_product(product: ProductCreate, db: Session = Depends(get_db)):
    nuevo_producto = Product(**product.model_dump())

    db.add(nuevo_producto)
    db.commit()
    db.refresh(nuevo_producto)

    return nuevo_producto

@app.put("/products/{product_id}", response_model = ProductOut)
def update_product(product_id:int, product:ProductCreate, db: Session = Depends(get_db)):
    producto = db.query(Product).filter(Product.id == product_id).first()

    if producto is None:
        raise HTTPException(status_code = 404, detail = "producto no encontrado")
    
    producto.name = product.name
    producto.price = product.price
    producto.stock = product.stock
    producto.category_id = product.category_id

    db.commit()
    db.refresh(producto)

    return producto

@app.delete("/products/{product_id}", status_code=204)
def delete_product(product_id: int, db: Session = Depends(get_db)):
    producto = db.query(Product).filter(Product.id == product_id).first()

    if producto is None:
        raise HTTPException(status_code=404, detail="Producto no encontrado")

    db.delete(producto)
    db.commit()

@app.post("/orders",response_model = OrderOut, status_code = 201)
def create_order(order: OrderCreate, db: Session = Depends(get_db)):
    cliente = db.query(Customer).filter(Customer.id == order.customer_id).first()

    if cliente is None:
        raise HTTPException(status_code = 404, detail = "Cliente no encontrado")
    
    productos = {}
    for item in order.items:
        producto = db.query(Product).filter(Product.id == item.product_id).first()

        if producto is None:
            raise HTTPException(status_code = 404, detail = f"Producto {item.product_id} no encontrado")
        
        productos[item.product_id] = producto
    
    nuevo_pedido = Order(customer_id = order.customer_id)
    db.add(nuevo_pedido)
    db.commit()
    db.refresh(nuevo_pedido)

    for item in order.items:
        producto = productos[item.product_id]
        nuevo_item = OrderItem(
            order_id = nuevo_pedido.id,
            product_id = item.product_id,
            quantity = item.quantity,
            unit_price = producto.price
        )
        db.add(nuevo_item)
    db.commit()
    db.refresh(nuevo_pedido)

    return nuevo_pedido