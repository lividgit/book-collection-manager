## How to Run

First, install the required packages:

```bash
pip install -r requirements.txt
```

### Start the FastAPI backend

Open a terminal in the project folder and run:

```bash
uvicorn backend.main:app --reload
```

The API runs at:

http://127.0.0.1:8000

The API documentation can be viewed at:

http://127.0.0.1:8000/docs

### Start the Flask website

Open a second terminal in the project folder and run:

```bash
python frontend/app.py
```

The website can be viewed at:

http://127.0.0.1:5000

## Running Tests

The project includes a test for the API's CRUD operations. To run it, use:

```bash
python -m pytest -v
```