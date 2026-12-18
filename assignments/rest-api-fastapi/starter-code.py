from fastapi import FastAPI, HTTPException
from pydantic import BaseModel


app = FastAPI(title="FastAPI Books")

books = [
    {"id": 1, "title": "The Hobbit", "author": "J.R.R. Tolkien", "year": 1937},
    {"id": 2, "title": "Charlotte's Web", "author": "E.B. White", "year": 1952},
    {"id": 3, "title": "A Wrinkle in Time", "author": "Madeleine L'Engle", "year": 1962},
]


class Book(BaseModel):
    title: str
    author: str
    year: int


@app.get("/")
def read_root():
    return {"message": "Welcome to the FastAPI Books API"}


@app.get("/health")
def health_check():
    return {"status": "ok"}
