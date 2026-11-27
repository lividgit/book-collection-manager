import requests
from flask import Flask, flash, redirect, render_template, request, url_for

app = Flask(__name__)
app.secret_key = "book-collection-dev-key"

API_URL = "http://127.0.0.1:8000"


def api_request(method, path, **kwargs):
    try:
        response = requests.request(method, f"{API_URL}{path}", timeout=5, **kwargs)
        response.raise_for_status()
        if response.content:
            return response.json()
        return None
    except requests.HTTPError as error:
        if error.response is not None and error.response.status_code == 404:
            return None
        flash("The API returned an error. Check that FastAPI is running.")
        return None
    except requests.RequestException:
        flash("Could not connect to the API. Make sure FastAPI is running.")
        return None


@app.route("/")
def index():
    search = request.args.get("search", "").strip()
    params = {"search": search} if search else {}
    books = api_request("GET", "/books", params=params) or []
    return render_template("index.html", books=books, search=search)


@app.route("/lookup", methods=["POST"])
def lookup_book():
    book_id = request.form.get("book_id", "").strip()
    if not book_id.isdigit():
        flash("Enter a valid book ID.")
        return redirect(url_for("index"))

    book = api_request("GET", f"/books/{book_id}")
    if book:
        return redirect(url_for("book_details", book_id=book_id))

    flash(f"No book was found with ID {book_id}.")
    return redirect(url_for("index"))


@app.route("/books/<int:book_id>")
def book_details(book_id):
    book = api_request("GET", f"/books/{book_id}")
    if book is None:
        return redirect(url_for("index"))
    return render_template("details.html", book=book)


@app.route("/books/add", methods=["GET", "POST"])
def add_book():
    if request.method == "POST":
        data = book_form_data()
        book = api_request("POST", "/books", json=data)
        if book:
            flash("Book added.")
            return redirect(url_for("book_details", book_id=book["id"]))
    return render_template("book_form.html", book=None, heading="Add a book")


@app.route("/books/<int:book_id>/edit", methods=["GET", "POST"])
def edit_book(book_id):
    book = api_request("GET", f"/books/{book_id}")
    if book is None:
        return redirect(url_for("index"))

    if request.method == "POST":
        changes = book_form_data()
        updated = api_request("PUT", f"/books/{book_id}", json=changes)
        if updated:
            flash("Book updated.")
            return redirect(url_for("book_details", book_id=book_id))

    return render_template("book_form.html", book=book, heading="Edit book")


@app.post("/books/<int:book_id>/delete")
def delete_book(book_id):
    result = api_request("DELETE", f"/books/{book_id}")
    if result is not None:
        flash("Book deleted.")
    return redirect(url_for("index"))


def book_form_data():
    year = request.form.get("publication_year", "").strip()
    rating = request.form.get("rating", "").strip()

    return {
        "title": request.form.get("title", "").strip(),
        "author": request.form.get("author", "").strip() or None,
        "publication_year": int(year) if year else None,
        "isbn": request.form.get("isbn", "").strip() or None,
        "genre": request.form.get("genre", "").strip() or None,
        "rating": float(rating) if rating else None,
        "language": request.form.get("language", "").strip() or None,
        "image_url": request.form.get("image_url", "").strip() or None,
    }


if __name__ == "__main__":
    app.run(debug=True, port=5000)
