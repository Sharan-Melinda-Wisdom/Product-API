from fastapi import FastAPI
import json

app = FastAPI()

# Function to read JSON file
def load_products():
    with open("data.json", "r") as file:
        data = json.load(file)
    return data

def save_data(products):
    with open("data.json", "w") as file:
        json.dump(products, file, indent=4)

# GET all products
@app.get("/products")
def get_products():
    return load_products()


# GET single product
@app.get("/products/{product_id}")
def get_product(product_id: int):
    products = load_products()
    for product in products:
        if product["id"] == product_id:
            return product
    return {"message": "Product not found"}


#to get one product by id
@app.get("/products/{product_id}")
def get_product(product_id: int):
    products = load_products()
    for product in products:
        if product["id"] == product_id:
            return product
    return {"message": "Product not found"}

# POST a new product
@app.post("/products")
def create_product(product: dict):
    products = load_products()
    products.append(product)
    save_data(products)
    return {"message": "Product created successfully"}


def save_data(data):
    with open("data.json", "w") as file:
        json.dump(data, file, indent=4)


#item to update

# PUT to update a product

@app.put("/products/{product_id}")
def update_product(product_id: int, updated_product: dict):
    products = load_products()
    
    for product in products:
        if product["id"] == product_id:
            product.update(updated_product)
            save_data(products)
            return {"message": "Product updated successfully"}
    
    return {"message": "Product not found"}

@app.delete("/products/{product_id}")
def delete_product(product_id: int):
    products = load_products()
    for product in products:
        if product["id"] == product_id:
            products.remove(product)
            save_data(products)
            return {"message": "Product deleted successfully"}
    return {"message": "Product not found"}