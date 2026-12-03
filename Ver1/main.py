from fastapi import Body, FastAPI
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

#Filter books by specific author
@app.get("/books/byauthor/")
async def read_author_by_query(author: str):
    books_to_return = []
    for book in BOOKS:
        if book.get("author").casefold() == author.casefold():
            books_to_return.append(book)
    return books_to_return

#Add a new book to the list using a POST request body
@app.post("/books/create_book")
async def create_book(new_book=Body()):
    BOOKS.append(new_book)

#Update a book using PUT Method
@app.put("/books/update_book")
async def update_book(updated_book=Body()):
    for i in range(len(BOOKS)):
        if BOOKS[i].get("title").casefold() == updated_book.get("title").casefold():
            BOOKS[i] = updated_book

#Delete a specific book by title
@app.delete("/books/delete_book/{book_title}")
async def delete_book(book_title: str):
    for i in range(len(BOOKS)):
        if BOOKS[i].get("title").casefold() == book_title.casefold():
            BOOKS.pop(i)
            break


