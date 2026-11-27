import csv
from pathlib import Path

from . import models
from .database import Base, SessionLocal, engine

CSV_FILE = Path(__file__).resolve().parent.parent / "data" / "books.csv"


def clean_year(value):
    try:
        return int(float(value))
    except (TypeError, ValueError):
        return None


def clean_rating(value):
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def import_books():
    if not CSV_FILE.exists():
        print("Could not find data/books.csv. Download the dataset and put it in the data folder.")
        return

    Base.metadata.create_all(bind=engine)
    db = SessionLocal()

    try:
        if db.query(models.Book).first():
            print("The database already has books. Skipping the import.")
            return

        added = 0
        with CSV_FILE.open("r", encoding="utf-8-sig", newline="") as csv_file:
            reader = csv.DictReader(csv_file)

            for row in reader:
                title = (row.get("title") or "").strip()
                if not title:
                    continue

                book = models.Book(
                    title=title,
                    author=(row.get("authors") or "").strip() or None,
                    publication_year=clean_year(row.get("original_publication_year")),
                    isbn=(row.get("isbn13") or row.get("isbn") or "").strip() or None,
                    rating=clean_rating(row.get("average_rating")),
                    language=(row.get("language_code") or "").strip() or None,
                    image_url=(row.get("image_url") or "").strip() or None,
                )
                db.add(book)
                added += 1

        db.commit()
        print(f"Imported {added} books.")
    finally:
        db.close()


if __name__ == "__main__":
    import_books()
