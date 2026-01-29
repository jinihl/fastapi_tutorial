from fastapi import FastAPI,status
from fastapi.exceptions import HTTPException
from pydantic import BaseModel
#from typing import Optional

books = [
    {
        "id": 1,
        "title": "The Alchemist",
        "author": "Paulo Coelho",
        "published_date": "1988-01-01"
    },
    {
        "id": 2,
        "title": "The God of Small Things",
        "author": "Arundhati Roy",
        "published_date": "1997-01-01"
    },
    {
        "id": 3,
        "title": "The White Tiger",
        "author": "Aravind Adiga",
        "published_date": "2008-01-01"
    },
    {
        "id": 4,
        "title": "The Place of Illusions",
        "author": "Chitra Banerjee Divakaruni",
        "published_date": "2008-02-12"
    },
]

app = FastAPI()

@app.get("/books")
def get_books():
    return books

#@app.get("/books/{book_id}")
#def get_book(book_id: int):
#    return books[book_id - 1]

@app.get("/books/{book_id}")
def get_books(book_id: int):
    for book in books:
        if book["id"] == book_id:
            return book

    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")
    #return None

class Book(BaseModel):
    id: int
    title: str
    author: str
    published_date: str

@app.post("/books")
def create_book(book: Book):
    new_book = book.model_dump()
    books.append(book)
    return books


class BookUpdate(BaseModel):
    title: str
    author: str
    published_date: str

@app.put("/books/{book_id}")
def update_book(book_id: int, book_update: BookUpdate):
    for book in books:
        if book["id"] == book_id:
            book["title"] = book_update.title
            book["author"] = book_update.author
            book["published_date"] = book_update.published_date
            return book

    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")

@app.delete("/books/{book_id}")
def delete_book(book_id: int):
    for book in books:
        if book["id"] == book_id:
            books.remove(book)
            return {"message": "Book deleted successfully"}

    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")
