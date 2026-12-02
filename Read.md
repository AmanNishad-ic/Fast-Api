<div align="center">

# ⚡ FastAPI Comprehensive Guide & Implementation

**A modular, hands-on repository covering essential to production-ready FastAPI concepts, architectures, and integrations.**

[![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-D71F00?style=for-the-badge&logo=sqlalchemy&logoColor=white)](https://www.sqlalchemy.org/)
[![JWT](https://img.shields.io/badge/OAuth2%20%26%20JWT-000000?style=for-the-badge&logo=jsonwebtokens&logoColor=white)](https://jwt.io/)
[![Pytest](https://img.shields.io/badge/Pytest-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white)](https://docs.pytest.org/)

</div>

---

## 📖 Overview

This repository is a structured reference and modular codebase designed to demonstrate how **FastAPI** works from the ground up. Each file and sub-package isolates a specific backend engineering concept—ranging from routing and Pydantic validation to OAuth2 JWT authentication, real-time WebSockets, rate limiting, caching, and automated testing.

---

## ✨ Feature Breakdown

| Category | Module / Folder | Description |
| :--- | :--- | :--- |
| **Core Routing** | `main.py`, `path_query_body.py` | Path parameters, query strings, request bodies, and JSON file reading (`data.json`). |
| **Data Validation** | `Pydantic.py`, `Nested_model.py`, `responce_model.py` | Schema enforcement, nested models (`User` + `Address`), and response filtering. |
| **CRUD Operations** | `CRUD_Opration.py` | Complete in-memory RESTful Create, Read, Update, and Delete endpoints. |
| **Error & Status** | `Status_code_Responses.py`, `Exception_Handling.py` | Custom HTTP status codes (`201`, `404`) and custom `Exception` handlers. |
| **Databases** | `sql_lite.py`, `SQLAIChemy.py`, `Database_Integration.py` | Raw `sqlite3` setup and full SQLAlchemy ORM CRUD operations. |
| **Security & Auth** | `Outh2.py`, `Dependency_Injection.py` | OAuth2 Password flow, JWT token creation/verification, `bcrypt` hashing, and `Depends()`. |
| **Middleware & Config** | `Middlewere.py`, `CORS_Handling.py`, `config.py`, `Environment_Variables.py` | Execution time logging middleware, CORS policies, and `.env` variable management. |
| **Files & Static** | `File_upload_static_files.py`, `uploads/` | Multipart file uploads (`UploadFile`) and serving static assets via `StaticFiles`. |
| **Real-Time** | `WebSocket.py` | Bi-directional WebSocket server endpoint (`/ws`) with JSON messaging. |
| **Performance** | `Caching/`, `Rate-Limiting/`, `Pagination/` | In-memory TTL caching (60s) and IP-based request throttling (`slowapi`). |
| **External Data** | `Therid_Party_API/`, `Web_Crawling/` | Consuming external REST APIs (`requests`) and scraping headlines (`BeautifulSoup4`). |
| **Testing** | `Testing_API/` | Automated endpoint unit tests using `pytest` and FastAPI's `TestClient`. |

---

## 📂 Repository Architecture

```text
fast_api/
├── Caching/
│   └── main.py                     # 60-second in-memory cache for scraped news
├── Pagination/
│   └── main.py                     # Pagination module placeholder
├── Rate-Limiting/
│   └── main.py                     # IP-based rate limiting (5 req/min) via SlowAPI
├── Testing_API/
│   ├── main.py                     # Target endpoints for unit testing
│   └── Test_Api.py                 # Pytest suite using TestClient
├── Therid_Party_API/
│   └── main.py                     # External REST API integration (JSONPlaceholder)
├── Web_Crawling/
│   └── main.py                     # Web scraping headlines with BeautifulSoup4
├── uploads/                        # Storage directory for uploaded static files
│
├── CRUD_Opration.py                # In-memory Todo CRUD API
├── CORS_Handling.py                # Cross-Origin Resource Sharing setup
├── Database_Integration.py         # Full SQLAlchemy + SQLite Todo CRUD API
├── Dependency_Injection.py         # Reusable auth & user dependencies with Depends()
├── Environment_Variables.py        # CORS configuration driven by environment settings
├── Exception_Handling.py           # Custom exception classes & JSON handlers
├── File_upload_static_files.py     # Upload, list, and serve static files
├── Middlewere.py                   # HTTP middleware for request timing logs
├── Nested_model.py                 # Nested Pydantic schemas
├── Outh2.py                        # OAuth2 + JWT login & protected routes
├── Pydantic.py                     # Base Pydantic imports & setup
├── SQLAIChemy.py                   # SQLAlchemy engine, session & model setup
├── Status_code_Responses.py        # Custom HTTP status codes & HTTPException
├── WebSocket.py                    # Real-time WebSocket communication endpoint
├── config.py                       # Environment loader using python-dotenv
├── data.json                       # Sample student dataset
├── main.py                         # Primary FastAPI entry point
├── path_query_body.py              # Path, query, and body parameter handling
├── responce_model.py               # Filtering sensitive fields with response_model
└── sql_lite.py                     # Native Python sqlite3 connection
```

---

## 🚀 Quick Start Guide

### 1. Clone & Set Up Environment

```bash
git clone <your-repository-url>
cd fast_api

# Create a virtual environment
python -m venv venv

# Activate on macOS / Linux
source venv/bin/activate

# Activate on Windows
venv\Scripts\activate
```

### 2. Install Dependencies

```bash
pip install fastapi uvicorn sqlalchemy pydantic python-dotenv requests beautifulsoup4 slowapi python-jose[cryptography] passlib[bcrypt] python-multipart pytest httpx
```

### 3. Environment Variables (Optional)

If you are running `config.py` or `Environment_Variables.py`, create a `.env` file in the root directory:

```env
origin=http://localhost:5173
DB_URL=sqlite:///./test_sqlalchemy.db
SECRET_KEY=your_super_secret_key
```

### 4. Run Any Module

Each file is self-contained and can be launched directly with **Uvicorn**:

```bash
# Run the main entry point
uvicorn main:app --reload

# Run OAuth2 JWT Authentication example
uvicorn Outh2:app --reload

# Run WebSocket server
uvicorn WebSocket:app --reload

# Run a module inside a subdirectory
uvicorn Rate-Limiting.main:app --reload
```

---

## 📚 Interactive API Docs

Once any server is running, FastAPI automatically generates interactive documentation:

* **Swagger UI:** [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
* **ReDoc:** [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)

---

## 🧪 Running Automated Tests

To execute the `pytest` suite inside `Testing_API/`:

```bash
cd Testing_API
pytest Test_Api.py -v
```