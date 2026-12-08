# Job Feed Backend

A Python-based job feed API built with FastAPI. It cleans and searches job listings, with support for fresher-focused filtering, city filtering, and role-based search.

## Features
- City name normalization and alias handling
- Experience-based fresher filtering
- Duplicate job removal
- Case-insensitive role and city search
- Newest-first sorting
- REST API built with FastAPI

## Tech Stack
- Python
- FastAPI
- Uvicorn
- Pytest

## Setup

```bash
git clone https://github.com/Kalash-Giripunje/job-feed-backend.git
cd job-feed-backend
python -m venv venv
```

Activate the virtual environment, then install dependencies:

```bash
pip install -r requirements.txt
```

## Run the API

```bash
uvicorn app:app --reload
```

API: http://127.0.0.1:8000

Interactive API documentation: http://127.0.0.1:8000/docs

## Example Endpoint

```http
GET /jobs?city=Pune&q=analyst
```

Optional parameter:

```http
GET /jobs?fresher_only=false
```

## Run Tests

```bash
python -m pytest -q
```
