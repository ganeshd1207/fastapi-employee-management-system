EMPLOYEE MANAGEMENT SYSTEM (FASTAPI)
==================================

An Employee Management System built using FastAPI with secure authentication
and role-based access control. This project demonstrates backend development
using FastAPI, JWT authentication, SQLAlchemy ORM, and Alembic migrations.

--------------------------------------------------
FEATURES
--------------------------------------------------
• User Registration & Login
• JWT Token-based Authentication
• Role-based Authorization
• Secure Password Hashing
• CRUD Operations for Employees
• Request & Response Validation using Pydantic
• Database Migrations using Alembic
• Interactive API Docs (Swagger UI)

--------------------------------------------------
TECH STACK
--------------------------------------------------
• Language        : Python
• Framework       : FastAPI
• Database        : SQLite / PostgreSQL
• ORM             : SQLAlchemy
• Migrations      : Alembic
• Authentication  : OAuth2 + JWT
• Validation      : Pydantic
• Server          : Uvicorn

--------------------------------------------------
PROJECT STRUCTURE
--------------------------------------------------
employee-management-system/
│
├── routers/
│   ├── auth_oauth2.py      # OAuth2 authentication logic
│   ├── auth_roles.py       # Role-based access control
│   ├── jwt_token.py        # JWT token creation & validation
│   ├── login.py            # Login endpoints
│   ├── users.py            # User-related APIs
│   └── employess.py        # Employee CRUD APIs
│
├── alembic/                # Database migrations
├── alembic.ini             # Alembic configuration
│
├── database.py             # Database connection setup
├── database_model.py       # SQLAlchemy models
├── pydantic_schema.py      # Pydantic schemas
├── hashing.py              # Password hashing utilities
├── main.py                 # FastAPI app entry point
│
├── requirements.txt        # Project dependencies
├── README.txt              # Project documentation
├── .env                    # Environment variables
└── .gitignore

--------------------------------------------------
INSTALLATION & SETUP
--------------------------------------------------
1. Clone the repository
   git clone <https://github.com/ganeshd1207/fastapi-employee-management-system.git>
   cd employee-management-system

2. Create a virtual environment
   python -m venv venv

3. Activate the virtual environment
   venv\Scripts\activate        (Windows)
   source venv/bin/activate    (Linux / Mac)

4. Install dependencies
   pip install -r requirements.txt

5. Run database migrations
   alembic upgrade head

6. Start the server
   uvicorn main:app --reload

--------------------------------------------------
API DOCUMENTATION
--------------------------------------------------
After starting the server, open:
• Swagger UI : http://127.0.0.1:8000/docs
• ReDoc      : http://127.0.0.1:8000/redoc

--------------------------------------------------
AUTHENTICATION FLOW
--------------------------------------------------
1. User registers using the signup API
2. User logs in with valid credentials
3. JWT access token is generated
4. Token must be passed in Authorization header
5. Role-based access is enforced for protected routes

--------------------------------------------------
LEARNING OUTCOMES
--------------------------------------------------
• FastAPI project structuring
• JWT authentication & authorization
• Role-based access control
• SQLAlchemy ORM usage
• Alembic migrations
• Real-world backend API development

--------------------------------------------------
FUTURE ENHANCEMENTS
--------------------------------------------------
• Refresh Token Support
• Pagination & Filtering
• Admin Dashboard APIs
• Docker Support
• Cloud Deployment

--------------------------------------------------
AUTHOR
--------------------------------------------------
Ganesh D
Aspiring Python Backend Developer
FastAPI | REST APIs | Authentication | SQL

--------------------------------------------------
LICENSE
--------------------------------------------------
This project is created for learning and demonstration purposes.
