from fastapi import FastAPI, Path, Query
from pydantic import BaseModel
from models import BOOKS, BookRequest, Book

app = FastAPI()

@app.get("/books")
async def read_all_books():
    """Return a list of all books"""
    return BOOKS


@app.get("/books/")
async def read_book_by_rating(book_rating: int = Query(gt=0, lt=6)):
    """Return a list of books filtered by rating."""
    books_to_return = []
    for book in BOOKS:
        if book.rating == book_rating:
            books_to_return.append(book)
    return books_to_return

@app.get("/books/publish/")
async def read_book_by_published_date(published_date: int = Query(min_length=1, max_length=4)):
    """Return a list of books filtered by published date."""
    books_to_return = []
    for book in BOOKS:
        if book.published_date == published_date:
            books_to_return.append(book)
    return books_to_return

@app.get("/books/{book_id}")
async def read_book(book_id: int = Path(gt=0)):
    """Return a book by its Book ID."""
    for book in BOOKS:
        if book.id == book_id:
            return book


@app.post("/create-book")
async def create_book(book_request: BookRequest):
    """Create a new book with validation and auto-generated ID"""
    new_book = Book(**book_request.model_dump())
    BOOKS.append(find_book_id(new_book))

def find_book_id(book: Book):
    """Assign a unique sequential ID to a new book"""
    book.id = 1 if len(BOOKS) == 0 else BOOKS[-1].id + 1
    return book

@app.put("/books/update_book")
async def update_book(book: BookRequest):
    """Update a book using its ID"""
    for i in range(len(BOOKS)):
        if BOOKS[i].id == book.id:
            BOOKS[i] = book

@app.delete("/books/{book_id}")
async def delete_book(book_id: int = Path(gt=0)):
    """Delete a book by its Book ID."""
    for i in range(len(BOOKS)):
        if BOOKS[i].id == book_id:
            BOOKS.pop(i)
            break



