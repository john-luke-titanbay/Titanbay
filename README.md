# Titanbay Private Market API

A RESTful API for managing private market funds, investors, and their investments.

# 🛠 Tech Stack

-   **Python 3.11+** with async/await
-   **FastAPI** - High-performance web framework
-   **SQLAlchemy (async)** - Modern async ORM
-   **PostgreSQL** - Robust relational database
-   **Pydantic** - Data validation
-   **Docker & Docker Compose** - Containerized environment

# 📁 Project Structure

```
app/
├── main.py                 # FastAPI application
├── database.py             # Database configuration
├── seed.py                 # Sample data seeding
├── models/                 # SQLAlchemy ORM models
├── schemas/                # Pydantic validation schemas
├── services/               # Business logic layer
├── endpoints/              # API endpoint definitions
└── tests/                  # Test suite
```

## 🔧 Configuration

### **Environment Variables**

Create a `.env` file in the project root with the following content:

```bash
# Database Configuration
POSTGRES_DB=titanbay
POSTGRES_USER=titanbay
POSTGRES_PASSWORD=titanbay
DATABASE_URL=postgresql+asyncpg://titanbay:titanbay@db:5432/titanbay
```

**Security Note:** These are development credentials for the assessment. In production, we would use strong, unique passwords and never commit real credentials to version control. The `.env` file is already included in `.gitignore` for security.

## 🚀 Quick Start

1. **Set up environment variables** (see [Configuration](#-configuration) section above)
2. **Start Docker Desktop** and wait for it to fully start (you'll see the Docker icon in the system tray)
3. **Run the API:**
    ```bash
    docker-compose up --build
    ```

The API will be available at `http://localhost:8000`.
The docs will be available at`http://localhost:8000/docs`.

The API automatically creates:

-   **Database tables** on startup
-   **Sample data** (5 funds, 5 investors, 5 investments)
-   **Ready-to-test endpoints** with comprehensive data

## API Endpoints

### Funds

-   `GET /funds` - Fetches all funds
-   `POST /funds` - Creates a new fund
-   `GET /funds/{id}` - Fetches a specific fund
-   `PUT /funds/{id}` - Updates an existing fund

### Investors

-   `GET /investors` - Fetches all investors
-   `POST /investors` - Creates a new investor

### Investments

-   `GET /funds/{fund_id}/investments` - Fetches investments for a fund
-   `POST /funds/{fund_id}/investments` - Creates an investment in a fund

## Example Usage

### Get all funds

```bash
curl http://localhost:8000/funds/
```

### Create a new fund

```bash
curl -X POST "http://localhost:8000/funds/" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Tech Growth Fund II",
    "target_size_usd": "50000000.00",
    "vintage_year": 2024,
    "status": "Fundraising"
  }'
```

### Create an investor

```bash
curl -X POST "http://localhost:8000/investors/" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Jane Doe",
    "email": "jane.doe@example.com",
    "investor_type": "Individual"
  }'
```

### Create an investment

```bash
curl -X POST "http://localhost:8000/funds/{fund_id}/investments" \
  -H "Content-Type: application/json" \
  -d '{
    "investor_id": "investor-uuid-here",
    "amount_usd": "2500000.00",
    "investment_date": "2024-01-15"
  }'
```

## 🧪 Testing

To make calls to the API, the easiest way is to use the **Interactive API Documentation (Swagger UI)**: http://localhost:8000/docs
You can test endpoints with a visual interface.
All you need to do is:

1. Click "Try it out" on any endpoint
2. Fill out with any required data (parameters/request bodies)
3. Click "Execute"

For advanced testing and automation, you can also use `curl` commands (via the Command Line) (see section [Example Usage](#example-usage)).

For Automated Testing, run the comprehensive test suite:

```bash
# Start the application (all services - database, API, pgAdmin)
docker-compose up -d

# Run all tests
docker-compose exec api pytest app/tests/

# Run tests with verbose output (show each test as it runs)
docker-compose exec api pytest app/tests/ -v
```

## 🗄️ Database Access

To view the database, the easiest way is with **pgAdmin**:

1. **Start all services:** ``

    ```bash
    docker-compose up -d
    ```

2. **Access pgAdmin:**

    - URL: http://localhost:5050
    - Email: `admin@admin.com`
    - Password: `admin`

3. **Connect to the database:**

    - Right-click "Servers" → "Create" → "Server"
    - **General tab:** Name: `Titanbay DB`
    - **Connection tab:**
        - Host name/address: `db`
        - Port: `5432`
        - Database: `titanbay`
        - Username: `titanbay`
        - Password: `titanbay`

4. **Browse your data:**
    - Expand `Titanbay DB` → `titanbay` → `Schemas` → `public` → `Tables`
    - View: `funds`, `investors`, `investments`

### **Command Line Database Access**

For quick database queries, you can use the Command Line directly:

```bash
# Connect to database
docker-compose exec db psql -U titanbay -d titanbay

# View  data
docker-compose exec db psql -U titanbay -d titanbay -c "<query>"

```
