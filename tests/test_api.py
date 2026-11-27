from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from backend.database import Base, get_db
from backend.main import app

test_engine = create_engine(
    "sqlite://",
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSession = sessionmaker(autocommit=False, autoflush=False, bind=test_engine)


def override_get_db():
    Base.metadata.create_all(bind=test_engine)
    db = TestingSession()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db
client = TestClient(app)


def test_book_crud():
    Base.metadata.drop_all(bind=test_engine)
    Base.metadata.create_all(bind=test_engine)

    new_book = {
        "title": "Test Book",
        "author": "Test Author",
        "publication_year": 2020,
        "isbn": "1234567890",
        "genre": "Fiction",
        "rating": 4.5,
        "language": "eng",
    }

    # Create
    response = client.post("/books", json=new_book)
    assert response.status_code == 201
    book_id = response.json()["id"]
    assert response.json()["title"] == "Test Book"

    # Read all
    response = client.get("/books")
    assert response.status_code == 200
    assert len(response.json()) == 1

    # Read one
    response = client.get(f"/books/{book_id}")
    assert response.status_code == 200
    assert response.json()["author"] == "Test Author"

    # Update
    response = client.put(f"/books/{book_id}", json={"rating": 4.8})
    assert response.status_code == 200
    assert response.json()["rating"] == 4.8

    # Delete
    response = client.delete(f"/books/{book_id}")
    assert response.status_code == 200
    assert response.json()["message"] == "Book deleted"

    response = client.get(f"/books/{book_id}")
    assert response.status_code == 404
