# My First FastAPI Application

A simple FastAPI backend with dummy in-memory data (no database required).

## Setup

1. (Optional but recommended) Create a virtual environment:
   ```
   python -m venv venv
   source venv/bin/activate      # On Windows: venv\Scripts\activate
   ```

2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

3. Run the application:
   ```
   uvicorn main:app --reload
   ```

4. Open your browser and visit:
   - http://127.0.0.1:8000/  → Welcome message
   - http://127.0.0.1:8000/docs  → Interactive Swagger UI (auto-generated docs)

## Available Endpoints

| Method | Endpoint              | Description                  |
|--------|------------------------|-------------------------------|
| GET    | `/`                    | Welcome message               |
| GET    | `/products`            | List all products             |
| GET    | `/products/{id}`       | Get a single product by ID    |
| GET    | `/users`                | List all users                |
| GET    | `/users/{id}`          | Get a single user by ID       |
| GET    | `/orders`               | List all orders               |
| GET    | `/orders/{id}`         | Get a single order by ID      |

All data is stored in-memory (Python dictionaries/lists) — no database setup needed.
