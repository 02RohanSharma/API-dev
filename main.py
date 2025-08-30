from fastapi import FastAPI
from models import Product
from motor.motor_asyncio import AsyncIOMotorClient

app = FastAPI()

# MongoDB connection
MONGO_URL = "mongodb://localhost:27017"
client = AsyncIOMotorClient(MONGO_URL)
db = client["products_db"]          # database name
collection = db["products"]         # collection name


# Welcome route
@app.get("/")
def welcome():
    return "Hey, Welcome"


# Get all products
@app.get("/products")
async def get_all_products():
    products = await collection.find().to_list(100)
    for product in products:
        product["_id"] = str(product["_id"])  # Convert ObjectId to str
    return products


# Get product by srNo
@app.get("/product/{srNo}")
async def get_product_by_srNo(srNo: int):
    product = await collection.find_one({"srNo": srNo})
    if product:
        product["_id"] = str(product["_id"])
        return product
    return {"error": "Product not found!"}


# Add new product
@app.post("/product")
async def add_new_product(product: Product):
    result = await collection.insert_one(product.dict())
    return {"inserted_id": str(result.inserted_id)}


# Update product
@app.put("/product/{srNo}")
async def update_product(srNo: int, product: Product):
    result = await collection.update_one(
        {"srNo": srNo},
        {"$set": product.dict()}
    )
    if result.modified_count == 1:
        return {"message": "Product updated"}
    return {"error": "Product not found!"}


# Delete product
@app.delete("/product/{srNo}")
async def delete_product(srNo: int):
    result = await collection.delete_one({"srNo": srNo})
    if result.deleted_count == 1:
        return {"message": "Product deleted"}
    return {"error": "Product not found!"}
