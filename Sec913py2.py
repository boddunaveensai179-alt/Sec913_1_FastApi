from fastapi import FastAPI

app = FastAPI()

products = [
    {"name": "Laptop", "price": 70000},
    {"name": "mobile", "price": 30000},
    {"name": "tablet", "price": 50000},
    {"name": "TV", "price": 40000}
]

@app.get("/products")
def get_products(min_price: int = 0, max_price: int = 100000):
    
    filtered = [p for p in products if min_price <= p["price"] <= max_price]
    sorted_products = sorted(filtered, key=lambda x: x["price"])
    
    return sorted_products