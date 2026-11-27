# Book Collection

A small full-stack book collection app. FastAPI handles the API and SQLite database. Flask provides the website and sends HTTP requests to the API.

## Project Layout

- `backend/` - FastAPI app, database setup, models, and CSV importer
- `frontend/` - Flask app, templates, and CSS
- `data/` - CSV dataset
- `tests/` - API tests

## Setup

Make sure Python is installed first.

Open a terminal in the project folder and create a virtual environment:

```cmd
python -m venv venv
```

Activate the virtual environment.

**Windows (Command Prompt):**
```cmd
venv\Scripts\activate.bat
```

**macOS/Linux:**
```bash
source venv/bin/activate
```

Install the required packages:

```bash
pip install -r requirements.txt
```

## Add the Book Dataset

The project already includes the `books.csv` dataset inside the `data` folder.

After installing the required packages, run the following command from the main project folder:

```bash
python -m backend.seed
```

This imports the books from the included CSV file into SQLite and creates the database. This only needs to be done during the initial setup.
## Run the Backend

Open a terminal in the project folder and run:

```bash
uvicorn backend.main:app --reload
```

The API runs at:

http://127.0.0.1:8000

The interactive API documentation is available at:

http://127.0.0.1:8000/docs

## Run the Frontend

Open a second terminal in the project folder and activate the same virtual environment.

Run:

```bash
python frontend/app.py
```

The website runs at:

http://127.0.0.1:5000

The Flask website communicates with FastAPI through HTTP requests. It does not connect directly to the SQLite database.

## Running Tests

The project includes tests for the API's CRUD operations.

Run:

```bash
python -m pytest -v
```