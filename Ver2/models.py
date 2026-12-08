from fastapi import FastAPI, Body
from pydantic import BaseModel, Field
from typing import Optional

class Book:
    id: int
    title: str
    author: str
    description: str
    published_date: int
    rating: int

    def __init__(self,id,title,author,description, published_date, rating):
        self.id = id
        self.title = title
        self.author = author
        self.description = description
        self.published_date = published_date
        self.rating = rating

# Pydantic Validation
class BookRequest(BaseModel):
    id: Optional[int] = Field(description="ID is not required on creation", default=None)
    title: str = Field(min_length=2)
    author: str = Field(min_length=2)
    description: str = Field(min_length=1, max_length=1000)
    published_date: int = Field(min_length=1, max_length=4)
    rating: int = Field(gt=0, lt=11)

    model_config = {
        "json_schema_extra":{
            "example": {
                "title": "A new book",
                "author": "New Author",
                "description": "A new description of the book",
                "published_date": "2020",
                "rating": 5,
            }
        }
    }


BOOKS = [
    Book(1, "Computer Science Pro", "Codingwithroby", "A very nice book!", 2023, 5),
    Book(2, "Be Fast with FastAPI", "Codingwithroby", "A great book!", 2024, 5),
    Book(3, "Master Endpoints", "Codingwithroby", "An awesome book!", 2024, 5),
    Book(4, "Clean Code", "Robert C. Martin", "A handbook of agile software craftsmanship.", 2008, 5),
    Book(5, "Dune", "Frank Herbert", "A classic sci-fi epic set on the desert planet Arrakis.", 1965, 5),
    Book(6, "1984", "George Orwell", "A dystopian novel about totalitarianism and surveillance.", 1949, 4),
    Book(7, "The Pragmatic Programmer", "Andrew Hunt", "Essential tips and practices for modern software developers.", 1999, 5),
    Book(8, "The Hobbit", "J.R.R. Tolkien", "Bilbo Baggins embarks on an unexpected fantasy adventure.", 1937, 4),
    Book(9, "A Brief History of Time", "Stephen Hawking", "An accessible exploration of cosmology and black holes.", 1988, 4),
    Book(10, "It", "Stephen King", "A terrifying horror story set in the town of Derry.", 1986, 3),
]