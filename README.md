# Notes Management REST API

A backend REST API built using **FastAPI** and **SQLAlchemy** to manage notes with filtering, pagination, and timestamp support.  
This project focuses on backend fundamentals, clean REST design, and database persistence.

---

## 📌 Project Overview

This application allows users to create, read, update, and delete notes.  
Each note supports optional categorization, pinning, and automatic timestamping.

The project was built as a **learning-focused backend application** to strengthen understanding of:
- REST API design
- Database integration
- ORM-based data handling
- Query parameter filtering
- Pagination
- Backend-owned timestamps

---

## 🚀 Features

- Create, update, delete, and retrieve notes
- Partial updates using **PATCH**
- Filtering by:
  - Category
  - Pinned status
- Pagination using `limit` and `offset`
- Automatic `created_at` timestamp (UTC)
- SQLite database with SQLAlchemy ORM
- Request and response validation using Pydantic
- Swagger/OpenAPI documentation

---

## 🛠 Tech Stack

- **Language:** Python
- **Framework:** FastAPI
- **Database:** SQLite
- **ORM:** SQLAlchemy
- **Validation:** Pydantic
- **Server:** Uvicorn

---
    
## Create and activate virtual environment
```bash
python -m venv .venv

.venv\Scripts\activate
```


