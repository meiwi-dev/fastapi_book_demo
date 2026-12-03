from fastapi import FastAPI
from books import BOOKS

app = FastAPI()

@app.get("/books")
async def read_all_books():
    return BOOKS

#Filter books by title using a path parameter
@app.get("/books/{book_title}")
async def read_book(book_title: str):
    for book in BOOKS:
        if book.get("title").casefold() == book_title.casefold():
            return book
    return {"message": "Book not found"}

#Filter books by category using a query parameter
@app.get("/books/")
async def read_category_by_query(category: str):
    books_to_return = []
    for book in BOOKS:
        if book.get("category").casefold() == category.casefold():
            books_to_return.append(book)
    return books_to_return

#Filter books by author (path parameter) AND category (query parameter)
@app.get("/books/byauthor/{book_author}")
async def read_author_category_by_query(book_author: str, category: str):
    books_to_return = []
    for book in BOOKS:
        if book.get("author").casefold() == book_author.casefold() and \
            book.get("category").casefold() == category.casefold():
            books_to_return.append(book)

    return books_to_return


