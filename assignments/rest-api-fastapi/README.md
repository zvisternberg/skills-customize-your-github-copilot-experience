# 📘 Assignment: Building REST APIs with FastAPI

## 🎯 Objective

Build a small REST API with FastAPI by creating routes, validating request data, and returning structured JSON responses.

## 📝 Tasks

### 🛠️ Create a Basic API

#### Description
Set up a FastAPI application and add routes that return simple JSON responses.

#### Requirements
Completed program should:

- Import and create a `FastAPI` application.
- Add a `GET /` route that returns a welcome message.
- Add a `GET /health` route that returns the API status.
- Run successfully with `uvicorn`.

### 🛠️ Add a Resource Route

#### Description
Create routes that let a client retrieve and add book resources.

#### Requirements
Completed program should:

- Define a list that stores at least three sample books.
- Add a `GET /books` route that returns all books.
- Add a `GET /books/{book_id}` route that returns one book.
- Return an HTTP 404 response when the requested book does not exist.

### 🛠️ Validate Request Data

#### Description
Use a Pydantic model to validate data sent when creating a book.

#### Requirements
Completed program should:

- Define a `Book` model with `title`, `author`, and `year` fields.
- Add a `POST /books` route that accepts a `Book` request body.
- Add the new book to the in-memory list and return it.
- Use FastAPI's automatic validation for invalid request data.

### 🛠️ Add Query Parameters

#### Description
Extend the books route with optional filtering and use a test client to verify the API.

#### Requirements
Completed program should:

- Allow `GET /books` to accept an optional `author` query parameter.
- Return only books whose author matches the query parameter.
- Write at least three tests using FastAPI's `TestClient`.
- Verify the welcome route, book listing route, and book creation route.
