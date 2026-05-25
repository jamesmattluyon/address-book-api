# 📒 Address Book API (FastAPI)

![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-Framework-009688.svg?logo=fastapi)
![Uvicorn](https://img.shields.io/badge/Uvicorn-ASGI-000000.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

A lightweight and fast **Address Book REST API** built using **FastAPI**, designed for managing contacts efficiently with clean architecture and high performance.

---

## ✨ Features

- ➕ Create new contacts
- 📖 Retrieve contact list
- 🔍 Get contact by ID
- ✏️ Update contact information
- ❌ Delete contacts
- ⚡ Fast performance using FastAPI
- 📄 Auto-generated API documentation (Swagger & ReDoc)

---
## 📁 Project Structure
```
address_book_api/
│
├── app/
│   ├── api/
│   ├── core/
│   ├── db/
│   ├── models/
│   ├── schemas/
│   ├── services/
│   ├── utils/
│   └── main.py
│
├── tests/
├── venv/
├── .gitignore
├── addresses.db
├── docker-compose.yml
├── Dockerfile
├── README.md
└── requirements.txt

```
---

## 🚀 Setup & Installation

### 1. Clone the Repository
```bash
git clone https://github.com/jamesmattluyon/address-book-api
cd address_book_api
```

### 2. Create Virtual Environment
```
python -m venv venv
```
### 3. Activate Virtual Environment

**Windows (PowerShell):**

```powershell
venv\Scripts\activate
```

You should see:

```powershell
(venv)
```

---

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Running the Application

Start the FastAPI server using Uvicorn:

```bash
uvicorn app.main:app --reload
```

Once running, you’ll see:

```text
INFO:     Uvicorn running on http://127.0.0.1:8000
INFO:     Application startup complete.
```

---

## 🌐 API Documentation

FastAPI automatically generates interactive docs:

- 📘 Swagger UI → http://127.0.0.1:8000/docs
- 📗 ReDoc → http://127.0.0.1:8000/redoc

---

## 📸 Screenshots

### 🔧 Project Setup
![Project Setup](screenshots/running cmd.png)

### 🚀 Running Server
![Running Server](screenshots/running server.png)

---

## 🛠 Tech Stack

- FastAPI – Web framework
- Uvicorn – ASGI server
- Pydantic – Data validation
- Python 3.8+

---

## 📌 Notes

- Ensure Python 3.8 or higher is installed
- Always activate the virtual environment before running
- If port `8000` is occupied:

```bash
uvicorn app.main:app --reload --port 8001
```

---

## 👨‍💻 Author

James Matthew Luyon

---

## 📄 License

This project is licensed under the MIT License.
