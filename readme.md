# 🧠 Second Brain API

A full-stack REST API application built using **FastAPI**, designed to perform intelligent text processing operations including:

- 📄 Text Summarization
- 🌍 Text Translation
- ✉️ AI Email Generation

The project follows a clean layered architecture with request validation, exception handling, structured logging, SQLite database integration, and interactive API documentation.

---

# Features

- FastAPI REST APIs
- Request Validation using Pydantic
- Exception Handling
- Structured Logging
- SQLite Database Integration
- SQLAlchemy ORM
- Environment Variable Configuration
- Modular Project Structure
- Interactive Swagger Documentation
- HTML, CSS & JavaScript Frontend

---

# Tech Stack

Backend

- FastAPI
- Python 3.13
- SQLAlchemy
- SQLite
- Pydantic
- Uvicorn

Frontend

- HTML5
- CSS3
- JavaScript

Libraries

- deep-translator
- python-dotenv

---

# Project Structure

```
second-brain-app/

│
├── app/
│   ├── core/
│   ├── database/
│   ├── routers/
│   ├── schemas/
│   ├── services/
│   ├── utils/
│   └── main.py
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── logs/
│
├── .env
├── .env.example
├── requirements.txt
├── README.md
└── second_brain.db
```

---

# API Endpoints

## 1. Summarize Text

```
POST /summarize/
```

Summarizes long text into a concise summary.

Example Request

```json
{
    "text":"Artificial Intelligence is transforming industries..."
}
```

---

## 2. Translate Text

```
POST /translate/
```

Translates text into supported languages.

Supported Languages

- English
- Hindi
- French
- German
- Spanish

Example Request

```json
{
    "text":"Hello World",
    "target_language":"Hindi"
}
```

---

## 3. Generate Email

```
POST /generate-email/
```

Generates a professional email based on purpose and tone.

Example

```json
{
    "purpose":"Requesting leave",
    "tone":"Professional"
}
```

---

## 4. Request History

```
GET /history/
```

Returns previously processed requests stored in SQLite.

---

# Request Validation

All APIs use **Pydantic models** to validate incoming requests.

Validation includes:

- Required fields
- Minimum length
- Maximum length
- Supported values using Literal

---

# Exception Handling

The application handles runtime errors using FastAPI HTTPException.

Examples include:

- Invalid Requests
- Translation Errors
- Internal Server Errors

---

# Logging

Logging is implemented using Python's logging module.

Every API request is logged including:

- API Calls
- Successful Operations
- Errors

Logs are stored inside:

```
logs/app.log
```

---

# Database

SQLite is used for storing request history.

Stored Information

- Endpoint
- Request
- Response
- Status
- Timestamp

---

# Environment Variables

Environment variables are managed using:

```
.env
```

Example

```
APP_NAME=Second Brain API
APP_VERSION=1.0.0
DATABASE_URL=sqlite:///second_brain.db
LOG_LEVEL=INFO
```

---

# Installation

Clone repository

```bash
git clone <repository-url>
```

Move into project

```bash
cd second-brain-app
```

Create Virtual Environment

```bash
python -m venv venv
```

Activate

Windows

```bash
venv\Scripts\activate
```

Install Dependencies

```bash
pip install -r requirements.txt
```

Run Server

```bash
python -m uvicorn app.main:app --reload
```

---

# API Documentation

Swagger UI

```
http://127.0.0.1:8000/docs
```

---

# Future Improvements

- JWT Authentication
- Docker Support
- PostgreSQL Integration
- LLM Integration
- User Authentication
- Deployment using Render or Railway

---

# Author

Shlok Jain

AI Engineer | Python Developer | GenAI Developer