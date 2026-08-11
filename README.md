# FastAPI Backend

Backend API project built with **FastAPI** and **Python**.

## 🚀 Technologies

- Python
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic
- JWT Authentication
- Uvicorn
- HTML Templates

## 📁 Project Structure

```text
FastAPI_Backend/
│
├── app/
│   ├── routes/
│   │   ├── products.py
│   │   └── users.py
│   │
│   ├── templates/
│   │   └── login.html
│   │
│   ├── auth.py
│   ├── database.py
│   ├── dependencies.py
│   ├── main.py
│   ├── models.py
│   ├── schemas.py
│   └── security.py
│
├── .gitignore
├── requirements.txt
└── README.md
```

⚙️ Installation
1. Clone the repository
git clone https://github.com/dimaprisaznuk64/FastAPI_Backend.git
2. Go to the project directory
cd FastAPI_Backend
3. Create a virtual environment
python -m venv .venv
4. Activate the virtual environment

Windows:

.venv\Scripts\activate
5. Install dependencies
pip install -r requirements.txt
▶️ Run the Application

Start the FastAPI server:

uvicorn app.main:app --reload

The API will be available at:

http://127.0.0.1:8000
📚 API Documentation

FastAPI automatically provides interactive API documentation.

Swagger UI
http://127.0.0.1:8000/docs
ReDoc
http://127.0.0.1:8000/redoc
🔐 Authentication

The project includes authentication functionality using JWT tokens.

Authentication-related logic is located in:

app/auth.py
app/security.py
app/dependencies.py
📡 API Routes

The project currently contains API routes for:

Users
Products
Authentication

Routes are located in:

app/routes/
📌 Project Status

🚧 Project is currently under development.

Planned improvements:

PostgreSQL
Alembic migrations
Docker
Improved authentication
More API endpoints
Automated tests
Deployment
👨‍💻 Author

Dmytro

GitHub: dimaprisaznuk64