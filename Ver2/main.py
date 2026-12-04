from fastapi import FastAPI, Body
from pydantic import BaseModel
from models import BOOKS, BookRequest, Book

app = FastAPI()

@app.get("/books")
async def read_all_books():
    return BOOKS

@app.post("/create-book")
async def create_book(book_request: BookRequest):
    new_book = Book(**book_request.model_dump())
    BOOKS.append(new_book)




