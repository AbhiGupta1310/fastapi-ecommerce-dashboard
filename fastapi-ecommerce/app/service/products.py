import json
from pathlib import Path
from typing import List, Dict
from schema.product import Product
from uuid import UUID

DATA_FILE = Path(__file__).parent.parent / "data" / "products.json"


def load_products() -> List[Dict]:
    if not DATA_FILE.exists():
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def get_all_products() -> List[Dict]:
    return load_products()


def save_products(products: List[Dict]) -> None:
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(products, file, indent=4, ensure_ascii=False)


def add_product(product: Dict) -> Dict:
    products = get_all_products()
    if any(p["sku"] == product["sku"] for p in products):
        raise ValueError("Product with this sku already exists.")
    products.append(product)
    save_products(products)
    return product


def delete_product(product_id: UUID) -> str:
    products = get_all_products()
    original_len = len(products)
    # products = [p for p in products if p["id"] != product_id]
    for idx, p in enumerate(products):
        if p["id"] == str(product_id):
            del products[idx]
            break
    if len(products) == original_len:
        return "Product not found."
    save_products(products)
    return "Successfully deleted the product."


def update_product(product_id: str, update_data: dict):
    products = get_all_products()

    for index, product_dict in enumerate(products):
        if product_dict["id"] != product_id:
            continue

        # 1️⃣ Load full Product model
        product = Product.model_validate(product_dict)

        # 2️⃣ Apply updates
        for key, value in update_data.items():
            if value is None:
                continue

            if isinstance(value, dict) and hasattr(product, key):
                nested = getattr(product, key)
                updated = nested.model_copy(update=value)
                setattr(product, key, updated)
            else:
                setattr(product, key, value)

        # 3️⃣ Save RAW data only (NO computed fields)
        products[index] = product.model_dump(
            mode="json",
            exclude={"discounted_price", "product_volume"},
        )
        save_products(products)

        # 4️⃣ RETURN Product → computed fields appear
        return product.model_dump()

    raise ValueError("Product not found!")
