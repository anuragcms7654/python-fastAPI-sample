from fastapi import FastAPI, HTTPException

app = FastAPI(
    title="My First FastAPI Application",
    description="A simple demo API with dummy in-memory data (no database).",
    version="1.0.0",
)

# ---------------------------------------------------------
# Dummy in-memory data
# ---------------------------------------------------------


products = [
    {"id": 0, "name": "Smartphone", "price": 30000, "category": "Electronics"},    
    {"id": 1, "name": "Laptop", "price": 55000, "category": "Electronics"},
    {"id": 2, "name": "Headphones", "price": 2000, "category": "Electronics"},
    {"id": 3, "name": "Coffee Mug", "price": 300, "category": "Kitchen"},
    {"id": 4, "name": "Office Chair", "price": 7500, "category": "Furniture"},
]

users = [
    {"id": 1, "name": "Amit Sharma", "email": "amit.sharma@example.com"},
    {"id": 2, "name": "Priya Verma", "email": "priya.verma@example.com"},
    {"id": 3, "name": "Rohan Gupta", "email": "rohan.gupta@example.com"},
]

orders = [
    {"id": 1, "user_id": 1, "product_id": 1, "quantity": 1},
    {"id": 2, "user_id": 2, "product_id": 3, "quantity": 2},
    {"id": 3, "user_id": 3, "product_id": 2, "quantity": 1},
]

# ---------------------------------------------------------
# Routes
# ---------------------------------------------------------


@app.get("/")
def read_root():
    return {"message": "Welcome to my first application"}


@app.get("/products")
def get_products():
    return {"count": len(products), "products": products}


@app.get("/products/{product_id}")
def get_product(product_id: int):
    for product in products:
        if product["id"] == product_id:
            return product
    raise HTTPException(status_code=404, detail="Product not found")


@app.get("/users")
def get_users():
    return {"count": len(users), "users": users}


@app.get("/users/{user_id}")
def get_user(user_id: int):
    for user in users:
        if user["id"] == user_id:
            return user
    raise HTTPException(status_code=404, detail="User not found")


@app.get("/orders")
def get_orders():
    return {"count": len(orders), "orders": orders}


@app.get("/orders/{order_id}")
def get_order(order_id: int):
    for order in orders:
        if order["id"] == order_id:
            return order
    raise HTTPException(status_code=404, detail="Order not found")
