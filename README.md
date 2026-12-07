
# Beep Job Feed API

A Python-based job feed application that cleans and filters
325 fictional job postings to identify fresher-friendly opportunities.

## Features

- City normalization and aliases
- Experience-based fresher filtering
- Case-insensitive duplicate removal
- Job search by city and role
- FastAPI REST endpoint
- Newest-first job sorting

## Tech Stack

- Python
- FastAPI
- Pytest
- JSON

## Installation

```bash
git clone https://github.com/CHARNAVI/job-feed-starter.git
cd job-feed-starter

python3 -m venv venv
source venv/bin/activate

pip install fastapi uvicorn pytest

pip install -r requirements.txt
```

## Run Tests

```bash
python -m pytest -q
```

## Start the API

```bash
uvicorn app:app --reload
```

## API Endpoints

GET /

GET /jobs

GET /jobs?city=Pune

GET /jobs?q=analyst

GET /jobs?city=Pune&q=analyst

GET /jobs?fresher_only=false

## API Documentation

Open /docs after starting the application.

## Data

The application uses 325 fictional job records
provided in data/jobs.json.









