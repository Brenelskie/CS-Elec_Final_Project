# 📚 Books REST API — Final Project (CSE1)
Author: **Brenel Nico M. Once**  
Course: **CS Elective 1**  
Instructor: **Sir Jerico**

This project is a fully-functional **CRUD REST API** built using **Flask**, **MySQL**, **JWT Authentication**, **Search**, **Pagination**, **XML/JSON Output**, and **Automated Tests**.

It serves as the Final Project requirement for CSE1.

---

# 🚀 Features Overview

### ✔ CRUD Operations  
- Create, Read, Update, Delete book records  
- Input validation & error handling included  

### ✔ Search Functionality  
- Search by title or author using `q` parameter  

### ✔ Pagination Support  
- `page` and `per_page` parameters  

### ✔ Dual Output: JSON & XML  
- Default: JSON  
- XML via:  
  ```
  GET /books/<id>?format=xml
  ```

### ✔ JWT Authentication  
- Login required for Create/Update/Delete  
- Secure API access with Bearer tokens  

### ✔ Automated CRUD Testing  
- Implemented using PyTest  
- Tests Login, GET, POST, PUT, DELETE  

### ✔ Database with 20 Records  
- Contains sample fiction, classics, and non-fiction books  

---

# 🧱 Project Structure

```
CS-Elec_Final_Project/
├─ sql/
│  └─ books_db.sql
├─ app/
│  ├─ app.py
│  ├─ db.py
│  ├─ utils.py
│  └─ routes.py
├─ tests/
│  └─ test_api.py
├─ .env
├─ README.md
└─ requirements.txt
```

---

# 🛠️ Setup Guide

## 1️⃣ Clone the Repository
```bash
git clone https://github.com/<your-username>/CS-Elec_Final_Project.git
cd CS-Elec_Final_Project
```

## 2️⃣ Create & Activate Virtual Environment
```bash
python -m venv .venv
.\.venv\Scripts\activate
```

## 3️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

## 4️⃣ Configure Environment Variables  
Create `.env` file:

```
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=09085125788
DB_NAME=book_api
DB_AUTH_PLUGIN=mysql_native_password

JWT_SECRET_KEY=change_this_secret_now
JWT_EXPIRES_HOURS=1
```

⚠️ Do NOT upload `.env` to GitHub.

---

# 🗄️ Database Setup

Open MySQL Workbench → Run:

```
sql/books_db.sql
```

This will:

✔ Create database `book_api`  
✔ Create `books` table  
✔ Insert 20 sample rows  

---

# ▶️ Running the API

Start the server:

```bash
python app/app.py
```

Server live at:

👉 **http://127.0.0.1:5000**

---

# 🌐 API Endpoints

## 🔹 Public Endpoints
| Method | URL | Description |
|--------|-----|-------------|
| GET | `/` | Homepage summary |
| GET | `/health` | API health check |
| GET | `/books` | List all books |
| GET | `/books?q=keyword` | Search books |
| GET | `/books?page=1&per_page=5` | Pagination |
| GET | `/books/<id>` | Get book (JSON) |
| GET | `/books/<id>?format=xml` | Get book (XML) |

---

# 🔐 Authentication

## Login
```
POST /auth/login
```

Request body:
```json
{
  "username": "admin",
  "password": "admin123"
}
```

Response:
```json
{
  "access_token": "your_token_here"
}
```

Use token:
```
Authorization: Bearer <token>
```

---

# 🛡️ Protected Endpoints (Require JWT)

| Method | URL | Description |
|--------|-----|-------------|
| POST | `/books` | Create book |
| PUT | `/books/<id>` | Update book |
| DELETE | `/books/<id>` | Delete book |

---

# ✏️ Example JSON Output

```json
{
  "id": 1,
  "title": "The Alchemist",
  "author": "Paulo Coelho",
  "genre": "Fiction",
  "year_published": 1988,
  "isbn": "9780061122415",
  "description": "A shepherd's journey to discover treasure and self.",
  "created_at": "2025-01-01 10:00:00"
}
```

---

# 📄 Example XML Output

```
GET /books/1?format=xml
```

```xml
<book>
  <id>1</id>
  <title>The Alchemist</title>
  <author>Paulo Coelho</author>
  <genre>Fiction</genre>
  <year_published>1988</year_published>
  <isbn>9780061122415</isbn>
  <description>A shepherd's journey...</description>
  <created_at>2025-01-01 10:00:00</created_at>
</book>
```

---

# 🧪 Running Tests

Make sure the API is running, then open a new terminal:

```bash
pytest -q
```

This will test:

✔ `/health`  
✔ Login  
✔ CRUD operations  
✔ JSON structure  

---

# 📊 ERD (Entity Relationship Diagram)

```
+-----------------------------+
|           books             |
+-----------------------------+
| id (PK)                     |
| title                       |
| author                      |
| genre                       |
| year_published              |
| isbn (unique)               |
| description                 |
| created_at                  |
+-----------------------------+
```

---

# 🎥 Video Demo Requirements

Your final video must show:

1. You present on camera  
2. Show SQL database  
3. Show project folder structure  
4. Explain important code (routes, db.py, utils, JWT)  
5. Demo all endpoints using Postman  
6. Run tests  
7. Explain XML formatting  
8. Explain search + pagination  
9. Explain why you used JWT + Blueprints  

**Video is required — no video = no grade.**

---

# ✔ Final Notes

- Keep repo organized with multiple commits  
- Use clear commit messages  
- Keep `.env` out of GitHub  
- Submit to Google Drive with:  
  ✔ Code  
  ✔ SQL  
  ✔ ERD  
  ✔ Video  
  ✔ GitHub repo link  

---

# 🎉 Thank You!

This completes the Final REST API project for CSE1.

