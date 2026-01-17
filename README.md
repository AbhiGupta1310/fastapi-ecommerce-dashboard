# 🛒 E-Commerce Product Management System

A full-stack product management system built with **FastAPI** and **Streamlit**, featuring complete CRUD operations, Pydantic validation, and an intuitive web interface.

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.104+-green.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-red.svg)
![Pydantic](https://img.shields.io/badge/Pydantic-2.0+-purple.svg)

---

## 📋 Table of Contents

- [Features](#-features)
- [Project Structure](#-project-structure)
- [Technologies Used](#-technologies-used)
- [Installation](#-installation)
- [Usage](#-usage)
- [API Endpoints](#-api-endpoints)
- [Pydantic Validation](#-pydantic-validation)
- [Deployment](#-deployment)
- [License](#-license)

---

## ✨ Features

### FastAPI Backend

- ✅ **Complete CRUD Operations** - Create, Read, Update, Delete products
- ✅ **RESTful API** - Well-structured endpoints with proper HTTP methods
- ✅ **Query Parameters** - Search, filter, sort, and paginate products
- ✅ **Path Parameters** - Get products by UUID
- ✅ **Pydantic Validation** - Robust data validation with custom validators
- ✅ **JSON File Storage** - Simple file-based database for products
- ✅ **Dependency Injection** - Clean code architecture with FastAPI dependencies
- ✅ **Error Handling** - Proper HTTP exceptions and status codes

### Streamlit Frontend

- ✅ **Interactive Web UI** - User-friendly interface for product management
- ✅ **View All Products** - Display products in table format with sorting
- ✅ **Detailed Product View** - Complete product information with computed fields
- ✅ **Add Products** - Form with validation for creating new products
- ✅ **Update Products** - Modify existing product details
- ✅ **Delete Products** - Safe deletion with preview confirmation
- ✅ **Search Functionality** - Search products by name with filters
- ✅ **Real-time Validation** - Uses Pydantic schemas for data validation

---

## 📁 Project Structure

```
fastapi-ecommerce/
│
├── app/                    # Main application directory
│   │
│   ├── __pycache__/        # Python cache files
│   │
│   ├── data/               # Data storage
│   │   └── products.json   # Main product database (JSON file storage)
│   │
│   ├── schema/             # Pydantic models
│   │   ├── __pycache__/
│   │   └── product.py      # Product, ProductUpdate, Seller, Dimensions schemas
│   │
│   ├── service/            # Business logic layer
│   │   ├── __pycache__/
│   │   └── products.py     # CRUD operations (get, add, update, delete)
│   │
│   ├── .env                # Environment variables (BASE_URL)
│   ├── main.py             # FastAPI application with all REST endpoints
│   ├── streamlit_app.py    # Streamlit web interface (GUI)
│   └── requirements.txt    # Python dependencies
│
└── README.md               # Project documentation (this file)
```

---

## 🛠 Technologies Used

| Technology        | Purpose                                          |
| ----------------- | ------------------------------------------------ |
| **Python 3.10+**  | Programming language                             |
| **FastAPI**       | High-performance web framework for building APIs |
| **Streamlit**     | Web app framework for data applications          |
| **Pydantic**      | Data validation using Python type annotations    |
| **Pandas**        | Data manipulation and display                    |
| **Uvicorn**       | ASGI server for FastAPI                          |
| **Python-dotenv** | Environment variable management                  |

---

## 🚀 Installation

### Prerequisites

- Python 3.10 or higher
- pip (Python package manager)

### Step 1: Clone the Repository

```bash
git clone https://github.com/yourusername/fastapi-ecommerce.git
cd fastapi-ecommerce/app
```

### Step 2: Create Virtual Environment

```bash
python -m venv venv

# On Windows
venv\Scripts\activate

# On macOS/Linux
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Create Environment File

Create a `.env` file in the root directory:

```env
BASE_URL=./data/products.json
```

### Step 5: Initialize Data

Make sure you're in the `app/` directory and the data folder exists:

```bash
# You should already be in app/ directory
# The data/ folder should already exist with products.json
# If not, create it:
mkdir -p data
echo "[]" > data/products.json
```

---

## 💻 Usage

### Running FastAPI Backend

Make sure you're in the `app/` directory, then start the FastAPI server:

```bash
cd app  # if not already in app directory
uvicorn main:app --reload
```

The API will be available at: **http://127.0.0.1:8000**

- **API Documentation (Swagger UI):** http://127.0.0.1:8000/docs
- **Alternative Documentation (ReDoc):** http://127.0.0.1:8000/redoc

### Running Streamlit Frontend

In a new terminal, navigate to the `app/` directory and run:

```bash
cd app  # if not already in app directory
streamlit run streamlit_app.py
```

The web interface will open at: **http://localhost:8501**

---

## 🔌 API Endpoints

### Base URL: `http://127.0.0.1:8000`

| Method   | Endpoint                 | Description        | Parameters                                          |
| -------- | ------------------------ | ------------------ | --------------------------------------------------- |
| `GET`    | `/`                      | Root endpoint      | -                                                   |
| `GET`    | `/products`              | Get all products   | `name`, `sort_by_price`, `order`, `limit`, `offset` |
| `GET`    | `/products/{product_id}` | Get product by ID  | `product_id` (UUID)                                 |
| `POST`   | `/products`              | Create new product | Request body (Product)                              |
| `PUT`    | `/products/{product_id}` | Update product     | `product_id` (UUID), Request body (ProductUpdate)   |
| `DELETE` | `/products/{product_id}` | Delete product     | `product_id` (UUID)                                 |

### Example API Requests

#### Get All Products

```bash
curl http://127.0.0.1:8000/products?limit=5&sort_by_price=true&order=asc
```

#### Get Product by ID

```bash
curl http://127.0.0.1:8000/products/0005a4ea-ce3f-4dd7-bee0-f4ccc70fea6a
```

#### Create Product

```bash
curl -X POST http://127.0.0.1:8000/products \
  -H "Content-Type: application/json" \
  -d '{
    "id": "new-uuid-here",
    "sku": "PROD-123-456",
    "name": "New Product",
    "description": "Product description",
    "category": "electronics",
    "brand": "BrandName",
    "price": 15000,
    "currency": "INR",
    "discount_percent": 10,
    "stock": 50,
    "is_active": true,
    "rating": 4.5,
    "tags": ["tag1", "tag2"],
    "image_urls": ["https://example.com/image.png"],
    "dimensions_cm": {
      "length": 30,
      "width": 20,
      "height": 5
    },
    "seller": {
      "seller_id": "seller-uuid",
      "name": "Seller Name",
      "email": "seller@example.com",
      "website": "https://seller.com"
    },
    "created_at": "2026-01-18T00:00:00Z"
  }'
```

---

## ✅ Pydantic Validation

### Product Schema Features

#### Field Validators

- **SKU Format:** Must contain hyphen and end with 3 digits (e.g., `PROD-123-456`)
- **Email Validation:** Must contain `@` and valid domain
- **Website Validation:** Must start with `http://` or `https://`
- **Price Range:** Between 0 and 1,000,000 INR
- **Discount Range:** Between 0% and 90%
- **Rating Range:** Between 0 and 5 stars
- **Stock:** Non-negative integer

#### Model Validators

- **Business Rule:** Active products cannot have zero stock
- **Computed Fields:**
  - `discounted_price`: Automatically calculated based on price and discount
  - `product_volume`: Calculated from dimensions (length × width × height)

#### Example Product Object

```json
{
  "id": "0005a4ea-ce3f-4dd7-bee0-f4ccc70fea6a",
  "sku": "XIAO-359GB-001",
  "name": "Xiaomi Model ProXr",
  "description": "Official Xiaomi product with manufacturer warranty",
  "category": "laptops",
  "brand": "Xiaomi",
  "price": 27000.0,
  "currency": "INR",
  "discount_percent": 20.0,
  "discounted_price": 21600.0,
  "stock": 27,
  "is_active": true,
  "rating": 4.8,
  "tags": ["charger", "screenguard", "tablet"],
  "image_urls": ["https://cdn.example.com/xiaomi/front.png"],
  "dimensions_cm": {
    "length": 27.4,
    "width": 20.8,
    "height": 1.9
  },
  "product_volume": 1082.75,
  "seller": {
    "seller_id": "73cbdd06-5668-4e52-b172-e765f8468398",
    "name": "Vijay Sales",
    "email": "support@mistore.in",
    "website": "https://www.mistore.in"
  },
  "created_at": "2024-09-06T00:00:00Z"
}
```

---

### Streamlit Web Interface

**View All Products**

- Display products in table format
- Sort by price (ascending/descending)
- Select products for detailed view
- Shows computed fields (discounted price, volume)

**Add Product**

- Complete form with validation
- Real-time Pydantic validation
- Success/error messages
- Shows computed fields after creation

**Update Product**

- Fetch product by UUID
- Pre-filled form with current values
- Partial updates supported
- Validation on update

**Delete Product**

- Preview product before deletion
- Confirmation required
- Safe deletion with feedback

**Search Product**

- Search by product name
- Filter and sort results
- Display matching products

---

## 🌐 Deployment

### Deploy on Streamlit Community Cloud

1. **Push to GitHub:**

   ```bash
   git add .
   git commit -m "Ready for deployment"
   git push origin main
   ```

2. **Deploy:**
   - Go to [share.streamlit.io](https://share.streamlit.io)
   - Sign in with GitHub
   - Click "New app"
   - Select repository and branch
   - Main file: `streamlit_app.py`
   - Click "Deploy"

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 👨‍💻 Author

**Abhi Gupta**

**⭐ If you found this project helpful, please give it a star!**
