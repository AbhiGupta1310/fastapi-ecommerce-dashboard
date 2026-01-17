from dotenv import load_dotenv
import os
from fastapi import FastAPI, HTTPException, Query, Path, Depends, Request
from fastapi.responses import JSONResponse
from service.products import (
    get_all_products,
    add_product,
    delete_product,
    update_product,
    load_products,
)
from schema.product import Product, ProductUpdate
from uuid import uuid4
from uuid import UUID
from datetime import datetime

load_dotenv()
app = FastAPI()


@app.middleware("http")
async def lifecycle(request: Request, call_next):
    print("Application startup logic here")
    response = await call_next(request)
    print("Application shutdown logic here")
    return response


def common_response():
    print("Common dependency executed")


@app.get("/", response_model=dict)
async def read_root(dep=Depends(common_response)):
    DB_PATH = os.getenv("BASE_URL")
    # return {"message": "Hello, World!", "data_path": DB_PATH}
    return JSONResponse(
        status_code=200, content={"message": "Hello, World!", "data_path": DB_PATH}
    )


# Query Parameters
@app.get("/products")
async def list_products(
    dep=Depends(load_products),
    name: str = Query(
        default=None,
        min_length=1,
        max_length=50,
        description="search by product by name",
    ),
    sort_by_price: bool = Query(default=False, description="sort products by price"),
    order: str = Query(
        default="asc", description="sort order when sort by price true asc, desc"
    ),
    limit: int = Query(
        default=5, ge=1, le=100, description="number of products to return"
    ),
    offset: int = Query(default=0, ge=0, le=1000, description="Pagination offset"),
):

    products = dep

    if name:
        needle = name.strip().lower()
        products = [p for p in products if needle in p.get("name", "").lower()]

    if not products:
        raise HTTPException(status_code=404, detail="No products found with given name")

    if sort_by_price:
        reverse = order == "desc"
        products.sort(key=lambda x: x.get("price", 0), reverse=reverse)

    return {
        "total": len(products),
        "current_showing": min(limit, len(products)),
        "items": products[offset : offset + limit],
    }


@app.get("/products/{product_id}")
def get_product_by_id(
    product_id: str = Path(
        ..., min_length=36, max_length=36, description="the UUID of the product"
    )
):
    products = get_all_products()
    product = [p for p in products if p.get("id") == product_id]
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product[0]


@app.post("/products", status_code=201)
def create_product(product: Product):
    product_dict = product.model_dump(mode="json")
    product_dict["id"] = str(uuid4())
    product_dict["created_at"] = datetime.utcnow().isoformat() + "Z"
    try:
        add_product(product_dict)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    return product.model_dump(mode="json")


@app.delete("/products/{product_id}")
def delete_product_endpoint(
    product_id: UUID = Path(..., description="the UUID of the product")
):
    result = delete_product(product_id)
    if result == "Product not found.":
        raise HTTPException(status_code=404, detail=result)
    return {"message": result}


@app.put("/products/{product_id}")
def update_product_endpoint(
    product_id: UUID = Path(..., description="Product UUID"),
    payload: ProductUpdate = ...,
):
    try:
        update_prod = update_product(
            str(product_id), payload.model_dump(mode="json", exclude_unset=True)
        )
        return update_prod
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
