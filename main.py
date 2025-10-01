from fastapi import FastAPI
from typing import List, Dict, Optional
from pydantic import BaseModel

app = FastAPI(title="Mi Primera API")

# -------------------------------
# MODELOS
# -------------------------------

class Product(BaseModel):
    name: str
    price: int  # en centavos para evitar decimales
    available: bool = True  # valor por defecto

class ProductResponse(BaseModel):
    id: int
    name: str
    price: int
    available: bool
    message: str = "Product retrieved successfully"

class ProductListResponse(BaseModel):
    products: List[ProductResponse]
    total: int
    message: str = "List retrieved successfully"


# BASE DE DATOS EN MEMORIA

products: List[dict] = []

# ENDPOINTS DE PRODUCTOS


@app.post("/products", response_model=ProductResponse)
def create_product(product: Product) -> ProductResponse:
    product_dict = product.dict()
    product_dict["id"] = len(products) + 1
    products.append(product_dict)

    return ProductResponse(
        id=product_dict["id"],
        name=product_dict["name"],
        price=product_dict["price"],
        available=product_dict["available"],
        message="Product created successfully"
    )

@app.get("/products", response_model=ProductListResponse)
def get_products() -> ProductListResponse:
    return ProductListResponse(
        products=products,
        total=len(products)
    )

@app.get("/products/{product_id}", response_model=ProductResponse)
def get_product(product_id: int):
    for product in products:
        if product["id"] == product_id:
            return ProductResponse(**product)
    return {"error": "Product not found"}

@app.get("/search")
def search_products(
    name: Optional[str] = None,
    max_price: Optional[int] = None,
    available: Optional[bool] = None
) -> dict:
    results = products.copy()

    if name:
        results = [p for p in results if name.lower() in p["name"].lower()]
    if max_price:
        results = [p for p in results if p["price"] <= max_price]
    if available is not None:
        results = [p for p in results if p["available"] == available]

    return {"results": results, "total": len(results)}

# -------------------------------
# OTROS ENDPOINTS DE EJEMPLO
# -------------------------------

@app.get("/")
def hello_world() -> dict:
    return {"message": "¡Mi primera API FastAPI!"}

@app.get("/info")
def info():
    return {"api": "FastAPI", "week": 1, "status": "running"}

@app.get("/greeting/{name}")
def greet_user(name: str) -> dict:
    return {"greeting": f"Hello {name}!"}

@app.get("/calculate/{num1}/{num2}")
def calculate(num1: int, num2: int) -> dict:
    return {"result": num1 + num2, "operation": "sum"}

@app.get("/fruits")
def get_fruits() -> List[str]:
    return ["apple", "banana", "orange"]

@app.get("/numbers")
def get_numbers() -> List[int]:
    return [1, 2, 3, 4, 5]

@app.get("/user/{user_id}")
def get_user(user_id: int) -> Dict[str, str]:
    return {
        "id": str(user_id),
        "name": "Demo User",
        "email": "demo@example.com"
    }
