# Secure Login System

A secure web application built with **Flask**, **Flask-SQLAlchemy**, **Flask-Bcrypt**, and **Flask-Login** featuring user registration, robust password hashing, input validation, and secure session management.

## 🚀 Key Features

- **Robust Password Hashing**: Utilizes `Flask-Bcrypt` to securely hash and verify user passwords before storing them.
- **SQL Injection & XSS Protection**: Leverages SQLAlchemy ORM's parameterized queries to prevent SQL injection, alongside input validation rules for username and password constraints.
- **Secure Session Management**: Employs `Flask-Login` for tracking authenticated users, managing session lifecycles, and protecting dashboard access.
- **Modern Responsive Design**: Clean, minimal, glassmorphism-inspired UI with custom typography (`Inter` Google Font) and interactive feedback.
- **Automated Tests**: Unit tests implemented using Python's built-in `unittest` framework to verify login correctness.

---

## 📁 File Structure

```text
secure_login_app/
├── app.py                 # Main entry point (Flask app)
├── database.db            # SQLite database (generated on first run)
├── requirements.txt       # Dependencies
├── README.md              # Project documentation
├── auth/
│   ├── __init__.py
│   ├── hashing.py         # Bcrypt hashing logic
│   └── validation.py      # Username/Password validation logic
├── static/
│   └── css/style.css      # CSS styling
├── templates/             # HTML files
│   ├── login.html
│   ├── register.html
│   └── dashboard.html
└── tests/
    └── test_login.py      # Unit tests for authentication
```

---

## 🛠️ Setup & Installation

### Prerequisites
- Python 3.8+ installed on your system.

### 1. Clone & Navigate
Navigate to your project directory:
```bash
cd secure_login_app
```

### 2. Set Up Virtual Environment
Create and activate a virtual environment to manage dependencies:

- **Windows (PowerShell)**:
  ```powershell
  python -m venv venv
  .\venv\Scripts\activate
  ```
- **macOS/Linux**:
  ```bash
  python3 -m venv venv
  source venv/bin/activate
  ```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

---

## 🏃 Running the Application

To start the Flask development server:
```bash
python app.py
```
Open your browser and navigate to **[http://127.0.0.1:5000](http://127.0.0.1:5000)**.

---

## 🧪 Running Unit Tests

Run the following command to execute the automated unit test suite:
```bash
python -m unittest discover tests
```
