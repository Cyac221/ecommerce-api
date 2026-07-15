# Ecommerce API

A practice project: an ecommerce REST API built with **FastAPI**, **SQLAlchemy**, and **PostgreSQL**, as an exercise to learn data engineering and API development.

## Stack

- **FastAPI** — web framework for building the API
- **SQLAlchemy** — ORM for modeling and querying the database
- **PostgreSQL** — relational database
- **Pydantic** — data validation and serialization
- **python-dotenv** — loads database credentials from a local `.env` file (never committed)

## Project structure

```
.
├── venv/                     # virtual environment (not committed)
├── requirements.txt          # project dependencies
├── .gitignore
├── README.md
└── ecommerce_api/
    ├── .env                  # DATABASE_URL and other secrets (not committed)
    └── app/
        ├── __init__.py
        ├── database.py       # engine, session, get_db() dependency
        ├── models.py         # SQLAlchemy models (tables)
        ├── schemas.py        # Pydantic schemas (validation/serialization)
        ├── seed.py           # script to seed the DB with sample data
        └── main.py           # entry point, defines the endpoints
```

## Data model

- **Customer**
- **Category** — product categories
- **Product** — belongs to a category
- **Order** — belongs to a customer
- **OrderItem** — line items of an order (bridge table between `Order` and `Product`, resolving the many-to-many relationship and storing quantity and price at time of purchase)

## Setup

### 1. Create the PostgreSQL database

With PostgreSQL installed and running, create a database (e.g. via `psql` or pgAdmin):

```sql
CREATE DATABASE ecommerce_db;
```

### 2. Configure environment variables

Create a `.env` file inside `ecommerce_api/` with your connection string:

```
DATABASE_URL=postgresql://postgres:YOUR_PASSWORD@localhost:5432/ecommerce_db
```

### 3. Install dependencies

From the project root:

```bash
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Load sample data

```bash
cd ecommerce_api
python -m app.seed
```

This creates 2 categories, a couple of products, one customer, and a sample order.

## Run the server

From `ecommerce_api/`:

```bash
python -m uvicorn app.main:app --reload
```

> On Windows, use `python -m uvicorn ...` instead of `uvicorn ...` directly — this avoids a known bug where the `--reload` auto-reloader subprocess fails to find the `app` package.

Open `http://127.0.0.1:8000/docs` for the interactive API documentation (Swagger UI), generated automatically by FastAPI from the code.

## Endpoints

| Method | Path | Description |
|---|---|---|
| GET | `/` | Health check |
| GET | `/products` | List all products |
| GET | `/products/{id}` | Get a product by id (404 if not found) |
| POST | `/products` | Create a product |
| PUT | `/products/{id}` | Update a product (404 if not found) |
| DELETE | `/products/{id}` | Delete a product (404 if not found) |
| POST | `/orders` | Create an order with one or more line items (`items`), validating that the customer and every product exist before writing anything to the database |

### Example: creating an order

```json
POST /orders
{
  "customer_id": 1,
  "items": [
    {"product_id": 2, "quantity": 1},
    {"product_id": 4, "quantity": 2}
  ]
}
```

Each line item's `unit_price` is automatically taken from the product's current price — clients can never submit their own price.

## Design notes

- Input schemas (`ProductCreate`, `OrderCreate`) are kept separate from output schemas (`ProductOut`, `OrderOut`): the API never exposes or accepts more fields than necessary.
- `POST /orders` validates that **all** products exist before creating the order, preventing orphaned orders if a `product_id` turns out to be invalid partway through the request.
- Database credentials live in a local `.env` file, never hardcoded or committed to version control.

## Next steps

- Automated tests with `pytest`
- Endpoints for `Customer` and `Category`
- Dockerize