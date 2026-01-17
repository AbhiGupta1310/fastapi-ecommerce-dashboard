import streamlit as st
import pandas as pd
from datetime import datetime
from uuid import uuid4, UUID
import sys
from pathlib import Path

# Add parent directory to path to import your modules
sys.path.append(str(Path(__file__).parent))

# Import YOUR functions and schemas
from service.products import (
    get_all_products,
    add_product,
    delete_product,
    update_product,
    load_products,
)
from schema.product import Product, ProductUpdate

# Configure page
st.set_page_config(
    page_title="Product Management System", page_icon="🛒", layout="wide"
)

# Custom CSS
st.markdown(
    """
    <style>
    .main-header {
        font-size: 2.5rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .success-msg {
        padding: 1rem;
        background-color: #d4edda;
        border-left: 4px solid #28a745;
        margin: 1rem 0;
    }
    .error-msg {
        padding: 1rem;
        background-color: #f8d7da;
        border-left: 4px solid #dc3545;
        margin: 1rem 0;
    }
    </style>
""",
    unsafe_allow_html=True,
)

# Title
st.markdown(
    "<h1 class='main-header'>🛒 E-Commerce Product Management System</h1>",
    unsafe_allow_html=True,
)

# Sidebar Navigation
st.sidebar.title("Navigation")
page = st.sidebar.radio(
    "Select Operation",
    [
        "📋 View All Products",
        "➕ Add Product",
        "✏️ Update Product",
        "🗑️ Delete Product",
        "🔍 Search Product",
    ],
)

# No helper function needed - using YOUR FastAPI endpoint logic directly!

# PAGE 1: View All Products
# if page == "📋 View All Products":
# st.header("📋 Product Inventory")

# col1, col2, col3 = st.columns(3)
# with col1:
#     sort_price = st.checkbox("Sort by Price")
# with col2:
#     order = st.selectbox("Order", ["asc", "desc"]) if sort_price else "asc"
# with col3:
#     limit = st.number_input(
#         "Products per page", min_value=5, max_value=100, value=10
#     )

# if st.button("🔄 Load Products"):
#     try:
#         # Use YOUR load_products function (dependency from FastAPI)
#         products = load_products()

#         if products:
#             # ✅ YOUR EXACT FASTAPI ENDPOINT LOGIC from main.py
#             # Filter by name (if needed in future)
#             # name = None  # Can add search functionality here

#             # Sort by price
#             if sort_price:
#                 reverse = order == "desc"
#                 products.sort(key=lambda x: x.get("price", 0), reverse=reverse)

#             # Pagination
#             total = len(products)
#             paginated_products = products[
#                 0:limit
#             ]  # offset can be added for pagination

#             st.success(
#                 f"Total Products: {total} | Showing: {len(paginated_products)}"
#             )

#             products_df = pd.DataFrame(paginated_products)

#             # Display simplified table
#             display_cols = [
#                 "name",
#                 "brand",
#                 "category",
#                 "price",
#                 "stock",
#                 "rating",
#                 "is_active",
#             ]
#             st.dataframe(products_df[display_cols], use_container_width=True)

#             # Detailed view
#             st.subheader("Detailed Product Information")
#             selected_product = st.selectbox(
#                 "Select product to view details",
#                 options=products_df["name"].tolist(),
#                 key="product_selector",
#             )

#             if selected_product:
#                 product = (
#                     products_df[products_df["name"] == selected_product]
#                     .iloc[0]
#                     .to_dict()
#                 )

#                 # Store in session state for persistence
#                 st.session_state["selected_product_details"] = product

#             # Display product details if available
#             if "selected_product_details" in st.session_state:
#                 product = st.session_state["selected_product_details"]

#                 col1, col2 = st.columns(2)
#                 with col1:
#                     st.write(f"**ID:** {product['id']}")
#                     st.write(f"**SKU:** {product['sku']}")
#                     st.write(f"**Name:** {product['name']}")
#                     st.write(f"**Brand:** {product['brand']}")
#                     st.write(f"**Category:** {product['category']}")
#                     st.write(f"**Description:** {product['description']}")
#                     st.write(f"**Price:** ₹{product['price']}")
#                     st.write(f"**Discount:** {product['discount_percent']}%")

#                 with col2:
#                     st.write(f"**Stock:** {product['stock']}")
#                     st.write(f"**Rating:** {product['rating']} ⭐")
#                     st.write(
#                         f"**Active:** {'✅' if product['is_active'] else '❌'}"
#                     )
#                     st.write(f"**Created:** {product['created_at']}")
#                     if "tags" in product and product["tags"]:
#                         st.write(f"**Tags:** {', '.join(product['tags'])}")

#                 with st.expander("📦 Dimensions"):
#                     dims = product.get("dimensions_cm", {})
#                     st.write(f"**Length:** {dims.get('length', 'N/A')} cm")
#                     st.write(f"**Width:** {dims.get('width', 'N/A')} cm")
#                     st.write(f"**Height:** {dims.get('height', 'N/A')} cm")

#                 with st.expander("🏪 Seller Information"):
#                     seller = product.get("seller", {})
#                     st.write(f"**Name:** {seller.get('name', 'N/A')}")
#                     st.write(f"**Email:** {seller.get('email', 'N/A')}")
#                     st.write(f"**Website:** {seller.get('website', 'N/A')}")

#                 with st.expander("🖼️ Images"):
#                     images = product.get("image_urls", [])
#                     for idx, img in enumerate(images, 1):
#                         st.write(f"Image {idx}: {img}")
#         else:
#             st.info("No products found in database")

#     except Exception as e:
#         st.error(f"Error loading products: {str(e)}")

# PAGE 1: View All Products
if page == "📋 View All Products":
    st.header("📋 Product Inventory")

    col1, col2, col3 = st.columns(3)
    with col1:
        sort_price = st.checkbox("Sort by Price")
    with col2:
        order = st.selectbox("Order", ["asc", "desc"]) if sort_price else "asc"
    with col3:
        limit = st.number_input(
            "Products per page", min_value=5, max_value=100, value=10
        )

    # ---- LOAD PRODUCTS ONCE (STATE-DRIVEN) ----
    if "products" not in st.session_state:
        st.session_state["products"] = load_products()

    if st.button("🔄 Reload Products"):
        st.session_state["products"] = load_products()

    products = st.session_state["products"]

    if not products:
        st.info("No products found in database")
        st.stop()

    # ---- SORT ----
    if sort_price:
        reverse = order == "desc"
        products = sorted(products, key=lambda x: x.get("price", 0), reverse=reverse)

    # ---- PAGINATION ----
    total = len(products)
    paginated_products = products[:limit]

    st.success(f"Total Products: {total} | Showing: {len(paginated_products)}")

    products_df = pd.DataFrame(paginated_products)

    display_cols = [
        "name",
        "brand",
        "category",
        "price",
        "stock",
        "rating",
        "is_active",
    ]
    st.dataframe(products_df[display_cols], use_container_width=True)

    # =================================================
    # 🔍 DETAILED PRODUCT VIEW (FIXED)
    # =================================================
    st.subheader("Detailed Product Information")

    product_names = products_df["name"].tolist()

    selected_product = st.selectbox(
        "Select product to view details",
        product_names,
    )

    # 🔑 ALWAYS recompute product on selection change
    product = next(p for p in paginated_products if p["name"] == selected_product)

    col1, col2 = st.columns(2)

    with col1:
        st.write(f"**ID:** {product['id']}")
        st.write(f"**SKU:** {product['sku']}")
        st.write(f"**Name:** {product['name']}")
        st.write(f"**Brand:** {product['brand']}")
        st.write(f"**Category:** {product['category']}")
        st.write(f"**Description:** {product['description']}")
        st.write(f"**Price:** ₹{product['price']}")
        st.write(f"**Discount:** {product['discount_percent']}%")

    with col2:
        st.write(f"**Stock:** {product['stock']}")
        st.write(f"**Rating:** {product['rating']} ⭐")
        st.write(f"**Active:** {'✅' if product['is_active'] else '❌'}")
        st.write(f"**Created:** {product['created_at']}")

        if product.get("tags"):
            st.write(f"**Tags:** {', '.join(product['tags'])}")

    with st.expander("📦 Dimensions"):
        dims = product.get("dimensions_cm", {})
        st.write(f"**Length:** {dims.get('length', 'N/A')} cm")
        st.write(f"**Width:** {dims.get('width', 'N/A')} cm")
        st.write(f"**Height:** {dims.get('height', 'N/A')} cm")

    with st.expander("🏪 Seller Information"):
        seller = product.get("seller", {})
        st.write(f"**Name:** {seller.get('name', 'N/A')}")
        st.write(f"**Email:** {seller.get('email', 'N/A')}")
        st.write(f"**Website:** {seller.get('website', 'N/A')}")

    with st.expander("🖼️ Images"):
        for idx, img in enumerate(product.get("image_urls", []), 1):
            st.write(f"Image {idx}: {img}")

# PAGE 2: Add Product
elif page == "➕ Add Product":
    st.header("➕ Add New Product")

    with st.form("add_product_form"):
        col1, col2 = st.columns(2)

        with col1:
            st.subheader("Basic Information")
            sku = st.text_input("SKU *", placeholder="XIAO-359GB-003")
            name = st.text_input("Product Name *", placeholder="Xiaomi Laptop")
            brand = st.text_input("Brand *", placeholder="Xiaomi")
            category = st.text_input("Category *", placeholder="laptops")
            description = st.text_area(
                "Description *", placeholder="Product description..."
            )

            st.subheader("Pricing")
            price = st.number_input(
                "Price (INR) *", min_value=0.0, max_value=1000000.0, value=25000.0
            )
            discount = st.number_input(
                "Discount % *", min_value=0.0, max_value=90.0, value=10.0
            )

            st.subheader("Inventory")
            stock = st.number_input("Stock *", min_value=0, value=10)
            is_active = st.checkbox("Active", value=True)
            rating = st.slider(
                "Rating *", min_value=0.0, max_value=5.0, value=4.5, step=0.1
            )

        with col2:
            st.subheader("Dimensions (cm)")
            length = st.number_input("Length *", min_value=0.1, value=27.4)
            width = st.number_input("Width *", min_value=0.1, value=20.8)
            height = st.number_input("Height *", min_value=0.1, value=1.9)

            st.subheader("Images")
            image_url_1 = st.text_input(
                "Image URL 1 *", placeholder="https://cdn.example.com/image1.png"
            )
            image_url_2 = st.text_input(
                "Image URL 2", placeholder="https://cdn.example.com/image2.png"
            )

            st.subheader("Tags")
            tags_input = st.text_input(
                "Tags (comma separated)", placeholder="laptop, gaming, premium"
            )

            st.subheader("Seller Information")
            seller_name = st.text_input("Seller Name *", placeholder="Vijay Sales")
            seller_email = st.text_input(
                "Seller Email *", placeholder="support@seller.com"
            )
            seller_website = st.text_input(
                "Seller Website *", placeholder="https://www.seller.com"
            )

        submitted = st.form_submit_button("✅ Add Product")

        if submitted:
            # Validate required fields
            if not all(
                [
                    sku,
                    name,
                    brand,
                    category,
                    description,
                    image_url_1,
                    seller_name,
                    seller_email,
                    seller_website,
                ]
            ):
                st.error("❌ Please fill all required fields marked with *")
            else:
                try:
                    # Prepare image URLs
                    image_urls = [image_url_1]
                    if image_url_2:
                        image_urls.append(image_url_2)

                    # Prepare tags
                    tags = (
                        [tag.strip() for tag in tags_input.split(",")]
                        if tags_input
                        else []
                    )

                    # Create product dictionary
                    product_data = {
                        "id": str(uuid4()),
                        "sku": sku,
                        "name": name,
                        "description": description,
                        "category": category,
                        "brand": brand,
                        "price": price,
                        "currency": "INR",
                        "discount_percent": discount,
                        "stock": stock,
                        "is_active": is_active,
                        "rating": rating,
                        "tags": tags,
                        "image_urls": image_urls,
                        "dimensions_cm": {
                            "length": length,
                            "width": width,
                            "height": height,
                        },
                        "seller": {
                            "seller_id": str(uuid4()),
                            "name": seller_name,
                            "email": seller_email,
                            "website": seller_website,
                        },
                        "created_at": datetime.utcnow().isoformat() + "Z",
                    }

                    # ✅ USE YOUR PYDANTIC SCHEMA FOR VALIDATION
                    validated_product = Product(**product_data)

                    # Convert to dict and use YOUR add_product function
                    product_dict = validated_product.model_dump(mode="json")
                    result = add_product(product_dict)

                    st.markdown(
                        "<div class='success-msg'>✅ Product added successfully!</div>",
                        unsafe_allow_html=True,
                    )

                    # Show validated product with computed fields
                    st.subheader("Product Details:")
                    st.write(
                        f"**Discounted Price:** ₹{validated_product.discounted_price}"
                    )
                    st.write(
                        f"**Product Volume:** {validated_product.product_volume} cm³"
                    )
                    st.json(result)

                except ValueError as e:
                    st.markdown(
                        f"<div class='error-msg'>❌ Validation Error: {str(e)}</div>",
                        unsafe_allow_html=True,
                    )
                except Exception as e:
                    st.markdown(
                        f"<div class='error-msg'>❌ Error: {str(e)}</div>",
                        unsafe_allow_html=True,
                    )

# PAGE 3: Update Product
elif page == "✏️ Update Product":
    st.header("✏️ Update Product")

    product_id = st.text_input("Enter Product ID", placeholder="Enter UUID")

    if st.button("🔍 Fetch Product"):
        if product_id:
            try:
                # Use YOUR get_all_products function
                products = get_all_products()
                product = [p for p in products if p.get("id") == product_id]

                if product:
                    st.session_state["current_product"] = product[0]
                    st.success("✅ Product loaded successfully!")
                else:
                    st.error("❌ Product not found")
            except Exception as e:
                st.error(f"Error: {str(e)}")
        else:
            st.warning("⚠️ Please enter a product ID")

    if "current_product" in st.session_state:
        product = st.session_state["current_product"]

        st.subheader(f"Updating: {product['name']}")

        with st.form("update_product_form"):
            col1, col2 = st.columns(2)

            with col1:
                name = st.text_input("Product Name", value=product.get("name", ""))
                brand = st.text_input("Brand", value=product.get("brand", ""))
                category = st.text_input("Category", value=product.get("category", ""))
                description = st.text_area(
                    "Description", value=product.get("description", "")
                )
                price = st.number_input(
                    "Price (INR)", min_value=0.0, value=float(product.get("price", 0))
                )
                discount = st.number_input(
                    "Discount %",
                    min_value=0.0,
                    max_value=90.0,
                    value=float(product.get("discount_percent", 0)),
                )

            with col2:
                stock = st.number_input(
                    "Stock", min_value=0, value=int(product.get("stock", 0))
                )
                is_active = st.checkbox("Active", value=product.get("is_active", True))
                rating = st.slider(
                    "Rating",
                    min_value=0.0,
                    max_value=5.0,
                    value=float(product.get("rating", 4.5)),
                    step=0.1,
                )

            update_submitted = st.form_submit_button("💾 Update Product")

            if update_submitted:
                try:
                    # Prepare update data
                    update_data = {
                        "name": name,
                        "brand": brand,
                        "category": category,
                        "description": description,
                        "price": price,
                        "discount_percent": discount,
                        "stock": stock,
                        "is_active": is_active,
                        "rating": rating,
                    }

                    # ✅ USE YOUR PYDANTIC ProductUpdate SCHEMA FOR VALIDATION
                    validated_update = ProductUpdate(**update_data)

                    # Convert to dict (exclude unset fields) and use YOUR update_product function
                    update_dict = validated_update.model_dump(
                        mode="json", exclude_unset=True
                    )
                    result = update_product(product_id, update_dict)

                    st.markdown(
                        "<div class='success-msg'>✅ Product updated successfully!</div>",
                        unsafe_allow_html=True,
                    )
                    st.json(result)
                    del st.session_state["current_product"]

                except ValueError as e:
                    st.markdown(
                        f"<div class='error-msg'>❌ Validation Error: {str(e)}</div>",
                        unsafe_allow_html=True,
                    )
                except Exception as e:
                    st.markdown(
                        f"<div class='error-msg'>❌ Error: {str(e)}</div>",
                        unsafe_allow_html=True,
                    )

# PAGE 4: Delete Product
elif page == "🗑️ Delete Product":
    st.header("🗑️ Delete Product")

    product_id_input = st.text_input(
        "Enter Product ID to Delete", placeholder="Enter UUID"
    )

    if st.button("🔍 Preview Product"):
        if product_id_input:
            try:
                # Use YOUR get_all_products function
                products = get_all_products()
                product = [p for p in products if p.get("id") == product_id_input]

                if product:
                    st.warning("⚠️ You are about to delete this product:")
                    st.json(product[0])
                    st.session_state["delete_preview"] = product_id_input
                else:
                    st.error("❌ Product not found")
            except Exception as e:
                st.error(f"Error: {str(e)}")
        else:
            st.warning("⚠️ Please enter a product ID")

    if "delete_preview" in st.session_state:
        st.divider()
        col1, col2 = st.columns([1, 3])
        with col1:
            if st.button("🗑️ Confirm Delete", type="primary"):
                try:
                    # Use YOUR delete_product function
                    result = delete_product(UUID(st.session_state["delete_preview"]))

                    if result == "Product not found.":
                        st.error(f"❌ {result}")
                    else:
                        st.markdown(
                            "<div class='success-msg'>✅ Product deleted successfully!</div>",
                            unsafe_allow_html=True,
                        )
                        del st.session_state["delete_preview"]
                except Exception as e:
                    st.error(f"Error: {str(e)}")
        with col2:
            if st.button("❌ Cancel"):
                del st.session_state["delete_preview"]
                st.rerun()

# PAGE 5: Search Product
elif page == "🔍 Search Product":
    st.header("🔍 Search Products")

    search_name = st.text_input(
        "Search by Product Name", placeholder="Enter product name..."
    )

    col1, col2 = st.columns(2)
    with col1:
        sort_price = st.checkbox("Sort by Price", value=False)
    with col2:
        order = st.selectbox("Order", ["asc", "desc"]) if sort_price else "asc"

    if st.button("🔍 Search"):
        if search_name:
            try:
                # Use YOUR load_products function
                products = load_products()

                # ✅ YOUR EXACT FASTAPI ENDPOINT LOGIC from main.py
                # Filter by name
                needle = search_name.strip().lower()
                products = [p for p in products if needle in p.get("name", "").lower()]

                if not products:
                    st.info("ℹ️ No products found with that name")
                else:
                    # Sort by price
                    if sort_price:
                        reverse = order == "desc"
                        products.sort(key=lambda x: x.get("price", 0), reverse=reverse)

                    st.success(f"✅ Found {len(products)} products")

                    products_df = pd.DataFrame(products)
                    display_cols = [
                        "name",
                        "brand",
                        "category",
                        "price",
                        "stock",
                        "rating",
                    ]
                    st.dataframe(products_df[display_cols], use_container_width=True)
            except Exception as e:
                st.error(f"Error: {str(e)}")
        else:
            st.warning("⚠️ Please enter a search term")

# Footer
st.sidebar.markdown("---")
st.sidebar.info(
    "💡 **Note:** This app uses your service/products.py functions directly!"
)
st.sidebar.markdown("---")
st.sidebar.markdown("Built with ❤️ using Streamlit")
