# User Authentication API

A secure user authentication API built with FastAPI, featuring JWT-based authentication, password hashing, and role-based access control.

## Features

- ✅ **User Registration & Login** - Secure signup and authentication
- ✅ **JWT-based Authentication** - Token-based authentication using JSON Web Tokens
- ✅ **Password Hashing** - Bcrypt password hashing for secure storage
- ✅ **Protected Routes** - Dependency-based authentication guards
- ✅ **Role-Based Access Control** - Admin and user roles with permission checks
- ✅ **OAuth2 Password Flow** - Standard OAuth2 password authentication
- ✅ **Environment Variables** - Secure configuration management

## Tech Stack

- **FastAPI** - Modern, fast web framework for building APIs
- **SQLAlchemy** - SQL toolkit and ORM
- **JWT (python-jose)** - JSON Web Token implementation
- **Bcrypt** - Password hashing library
- **Pydantic** - Data validation using Python type annotations
- **SQLite** - Lightweight database (configurable to PostgreSQL)

## Project Structure

```
authentication/
├── app/
│   ├── __init__.py
│   ├── main.py          # FastAPI application entry point
│   ├── models.py        # SQLAlchemy database models
│   ├── schemas.py       # Pydantic schemas for request/response
│   ├── routes.py        # API route handlers
│   ├── auth.py          # Authentication utilities (JWT, password hashing)
│   ├── deps.py          # Dependency injection (auth guards)
│   ├── database.py      # Database connection and session management
│   └── config.py        # Configuration and environment variables
├── .env                 # Environment variables (create this)
├── pyproject.toml       # Project dependencies
└── README.md
```

## Setup

### Prerequisites

- Python 3.13 or higher
- pip or uv package manager

### Installation

1. **Clone the repository** (or navigate to the project directory)

2. **Create a virtual environment** (recommended):
   ```bash
   python -m venv .venv
   ```

3. **Activate the virtual environment**:
   - Windows:
     ```bash
     .venv\Scripts\activate
     ```
   - Linux/Mac:
     ```bash
     source .venv/bin/activate
     ```

4. **Install dependencies**:
   ```bash
   pip install -e .
   ```
   Or if using `uv`:
   ```bash
   uv sync
   ```

5. **Create a `.env` file** in the project root:
   ```env
   DATABASE_URL=sqlite:///./auth.db
   JWT_SECRET=your-secret-key-change-this-in-production
   JWT_ALGORITHM=HS256
   ACCESS_TOKEN_EXPIRE_MINUTES=30
   ```

   **Important**: Change `JWT_SECRET` to a secure random string in production!

## Running the Application

### Development Server

```bash
uvicorn app.main:app --reload
```

Or using Python directly:

```bash
python -m app.main
```

The API will be available at:
- **API**: http://localhost:8000
- **Interactive API Docs**: http://localhost:8000/docs
- **Alternative Docs**: http://localhost:8000/redoc

## API Endpoints

### Authentication Endpoints

#### Register a New User
```http
POST /register
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "securepassword123"
}
```

**Response:**
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

#### Login
```http
POST /login
Content-Type: application/x-www-form-urlencoded

username=user@example.com
password=securepassword123
```

**Response:**
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

### Protected Endpoints

All protected endpoints require a Bearer token in the Authorization header:

```http
Authorization: Bearer <your_access_token>
```

#### Get Current User
```http
GET /me
Authorization: Bearer <token>
```

**Response:**
```json
{
  "id": 1,
  "email": "user@example.com",
  "is_active": true,
  "role": "user",
  "created_at": "2024-01-01T00:00:00Z",
  "updated_at": "2024-01-01T00:00:00Z"
}
```

#### Admin Endpoint (Admin Only)
```http
GET /admin/ping
Authorization: Bearer <admin_token>
```

**Response:**
```json
{
  "message": "Admin pinged successfully"
}
```

### User Management Endpoints

#### Create User
```http
POST /users
Content-Type: application/json

{
  "email": "newuser@example.com",
  "password": "password123"
}
```

#### Get All Users
```http
GET /users
Authorization: Bearer <token>
```

#### Get User by ID
```http
GET /users/{user_id}
Authorization: Bearer <token>
```

#### Update User
```http
PUT /users/{user_id}
Authorization: Bearer <token>
Content-Type: application/json

{
  "email": "updated@example.com",
  "password": "newpassword",
  "is_active": true,
  "role": "user"
}
```

#### Delete User (Soft Delete)
```http
DELETE /users/{user_id}
Authorization: Bearer <token>
```

## Authentication Flow

1. **Register/Login**: User provides email and password
2. **Token Generation**: Server validates credentials and generates JWT token
3. **Token Usage**: Client includes token in `Authorization: Bearer <token>` header
4. **Token Validation**: Protected routes validate token and extract user information
5. **Role Checking**: Admin endpoints verify user has required role

## Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `DATABASE_URL` | Database connection string | `sqlite:///./auth.db` |
| `JWT_SECRET` | Secret key for JWT signing | `dev-secret-key-change-in-production` |
| `JWT_ALGORITHM` | JWT signing algorithm | `HS256` |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Token expiration time in minutes | `30` |

## Testing with cURL

### Register
```bash
curl -X POST "http://localhost:8000/register" \
  -H "Content-Type: application/json" \
  -d '{"email": "test@example.com", "password": "testpass123"}'
```

### Login
```bash
curl -X POST "http://localhost:8000/login" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=test@example.com&password=testpass123"
```

### Get Current User
```bash
curl -X GET "http://localhost:8000/me" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

### Admin Ping
```bash
curl -X GET "http://localhost:8000/admin/ping" \
  -H "Authorization: Bearer ADMIN_ACCESS_TOKEN"
```

## Testing with HTTPie

### Register
```bash
http POST http://localhost:8000/register email=test@example.com password=testpass123
```

### Login
```bash
http --form POST http://localhost:8000/login username=test@example.com password=testpass123
```

### Get Current User
```bash
http GET http://localhost:8000/me "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

## Security Features

- **Password Hashing**: Passwords are hashed using bcrypt before storage
- **JWT Tokens**: Secure token-based authentication
- **Token Expiration**: Tokens expire after configured time
- **Role-Based Access**: Endpoints can require specific user roles
- **Input Validation**: Pydantic schemas validate all inputs
- **SQL Injection Protection**: SQLAlchemy ORM prevents SQL injection

## Database

The application uses SQLite by default (configured via `DATABASE_URL`). The database file (`auth.db`) will be created automatically on first run.

To use PostgreSQL, update your `.env`:
```env
DATABASE_URL=postgresql://user:password@localhost/dbname
```

