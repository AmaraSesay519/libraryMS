# 📚 Welcome to Amara Sesay & Yusif Koroma Library Management System

A backend system with full CRUD (Create, Read, Update, Delete) operations, built with **Flask** and **PostgreSQL**, as the Second Semester Project for the **Database Management System II (CS3123)** module at the **University of Makeni**.

## 👥 Team

## Team Members

| Name | Student ID | Role & Responsibilities |
|------|:----------:|-------------------------|
| **Amara Sesay** | **10519** | Develop and maintain the backend, database integration, REST APIs, authentication, and server-side logic. |
| **Yusif Koroma** | **10229** | Design and develop the frontend web interface, implement responsive layouts, and integrate the user interface with backend services. |


## 📖 About the Project

This system allows a library to manage its book records digitally. It provides a RESTful API to add, view, update, and delete books, backed by a PostgreSQL database. A simple web-based frontend is also included so the system can be demonstrated without needing Postman.

## 🛠️ Tech Stack

- **Backend:** Python, Flask, Flask-SQLAlchemy
- **Database:** PostgreSQL
- **Frontend:** HTML, CSS, JavaScript
- **Testing:** Postman

## 📂 Project Structure

```
library_backend/
├── app.py                # Main Flask application (routes + database model)
├── templates/
│   └── index.html        # Frontend page
├── static/
│   ├── style.css          # Frontend styling
│   └── script.js          # Frontend logic (calls the API)
├── venv/                  # Python virtual environment (not pushed to GitHub)
└── README.md
```

## ⚙️ Setup Instructions

### 1. Clone the repository
```bash
git clone https://github.com/AmaraSesay519/libraryMS.git
cd library-management-system
```

### 2. Create and activate a virtual environment
```bash
python -m venv venv
venv\Scripts\activate      # Windows
source venv/bin/activate   # Mac/Linux
```

### 3. Install dependencies
```bash
pip install flask flask-sqlalchemy psycopg2-binary
```

### 4. Set up the PostgreSQL database
Open PostgreSQL (psql) and run:
```sql
CREATE DATABASE library_db;
```

Then create the table:
```sql
CREATE TABLE books (
    id SERIAL PRIMARY KEY,
    title VARCHAR(200) NOT NULL,
    author VARCHAR(100) NOT NULL,
    year_published INT,
    available BOOLEAN DEFAULT TRUE
);
```

### 5. Update your database connection
In `app.py`, update this line with your own PostgreSQL username and password:
```python
app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql://postgres:YOUR_PASSWORD@localhost:5432/library_db'
```

### 6. Run the application
```bash
python app.py
```

The app will run at: `http://127.0.0.1:5000`

## 🔗 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/books` | Add a new book |
| GET | `/books` | Get all books |
| GET | `/books/<id>` | Get a single book by id |
| PUT | `/books/<id>` | Update a book by id |
| DELETE | `/books/<id>` | Delete a book by id |

### Example: Create a book
```json
POST /books
{
    "title": "Things Fall Apart",
    "author": "Chinua Achebe",
    "year_published": 1958,
    "available": true
}
```

## 🖥️ Frontend

A simple web page is included at `http://127.0.0.1:5000/`, where you can add books, view them in a table, toggle availability, and delete them — without needing Postman.

## 🧪 Testing

All endpoints were tested using Postman, confirming correct status codes:
- `201 Created` for successful creation
- `200 OK` for successful read/update
- Confirmation message for successful deletion

## 📌 Notes

- This project uses SQLAlchemy (an ORM) to prevent SQL injection.
- Full academic documentation, including the ER diagram, system architecture diagram, and challenges faced, is available in the project report submitted separately.

## 📄 License

This project was developed for academic purposes as part of the CS3123 module for the second semester examination mini project.
