# FastAPI Auth API

Simple authentication and analytics API built with FastAPI, SQLAlchemy, Pydantic, JWT, and password hashing.

## Features

- User registration and login
- JWT-based authentication
- Role-based authorization (`admin` and `client`)
- Admin-only user listing, update, and delete
- Public analytics endpoints
- Validation for names, email, phone number, age, and user type
- Duplicate email protection
- Pagination and filtering on `GET /users`

## Project Structure

```text
.
|-- app
|   |-- config.py
|   |-- crud.py
|   |-- database.py
|   |-- dependencies.py
|   |-- models.py
|   |-- schemas.py
|   |-- security.py
|   `-- routes
|       |-- auth.py
|       |-- stats.py
|       `-- users.py
|-- main.py
|-- postman_collection.json
|-- requirements.txt
`-- .env.example
```

## Setup

1. Create and activate a virtual environment.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Copy `.env.example` to `.env` if you want to change the defaults.
4. Start the application:

```bash
uvicorn main:app --reload
```

The default setup uses a local SQLite file: `fastapi_auth.db`.

## Main Endpoints

- `POST /register`
- `POST /login`
- `GET /users`
- `PUT /users/{id}`
- `DELETE /users/{id}`
- `GET /stats/count`
- `GET /stats/average-age`
- `GET /stats/top-cities`

## Admin Access

`GET /users`, `PUT /users/{id}`, and `DELETE /users/{id}` require a Bearer token from a user with `user_type=admin`.

## Optional Filters

`GET /users` supports:

- `page`
- `page_size`
- `city`
- `user_type`
- `min_age`
- `max_age`
- `name`

## Postman

Import `postman_collection.json` into Postman and set:

- `base_url`
- `token`
