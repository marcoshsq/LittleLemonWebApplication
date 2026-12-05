# Little Lemon — Back-End Developer Capstone

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-092E20?logo=django&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-4479A1?logo=mysql&logoColor=white)
![REST API](https://img.shields.io/badge/REST-API-blue)

## About the Project

This project was developed as part of the Meta Back-End Developer Professional Certificate on Coursera.

It implements a RESTful API for the Little Lemon restaurant, providing menu management, table reservations, user registration, and token-based authentication.

## Features

- Django-powered HTML homepage
- MySQL database integration
- Menu management API
- Table booking API
- User registration and authentication
- CRUD operations
- Automated unit tests
- Insomnia REST client compatibility

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Django | Back-end framework |
| Django REST Framework | REST API development |
| MySQL | Relational database |
| Djoser | User authentication |
| Pipenv | Dependency management |
| Insomnia | API testing |

## Getting Started

### 1. Install dependencies

```bash
pipenv install
pipenv shell
```

### 2. Configure the database

Create a local MySQL database:

```sql
CREATE DATABASE littlelemon CHARACTER SET utf8mb4;
```

Configure the following environment variables with your local MySQL credentials:

- `MYSQL_USER`
- `MYSQL_PASSWORD`
- `MYSQL_DATABASE` (optional)
- `MYSQL_HOST` (optional)
- `MYSQL_PORT` (optional)

### 3. Apply migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 4. Start the application

```bash
python manage.py runserver
```

The application will be available at:

http://127.0.0.1:8000/

## API Documentation

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Restaurant homepage |
| GET | `/restaurant/menu/` | List menu items |
| POST | `/restaurant/menu/` | Create a menu item |
| GET | `/restaurant/menu/1/` | Retrieve a menu item |
| PUT | `/restaurant/menu/1/` | Update a menu item |
| DELETE | `/restaurant/menu/1/` | Delete a menu item |
| GET | `/restaurant/booking/tables/` | List reservations |
| POST | `/restaurant/booking/tables/` | Create a reservation |
| GET | `/restaurant/booking/tables/1/` | Retrieve a reservation |
| PUT | `/restaurant/booking/tables/1/` | Update a reservation |
| DELETE | `/restaurant/booking/tables/1/` | Delete a reservation |
| POST | `/auth/users/` | Register a user |
| POST | `/auth/token/login/` | Obtain an authentication token |
| POST | `/auth/token/logout/` | Log out |

## Authentication

Register a user through `/auth/users/` and obtain an authentication token through `/auth/token/login/`.

Include the following headers when accessing protected endpoints:

```text
Authorization: Token YOUR_TOKEN
Content-Type: application/json
```

## Running Tests

```bash
python manage.py test
```

The MySQL user must have permission to create a test database.

## Peer Review

Detailed API testing instructions and sample request bodies are available in [Readme.txt](./Readme.txt).

This project is intended for local development and educational purposes.

## Author

**Marcos Henrique Silva Quirino**

[GitHub](https://github.com/marcoshsq) | [LinkedIn](https://www.linkedin.com/in/marcoshsq/)

---

Developed as part of the Meta Back-End Developer Professional Certificate — Coursera.
