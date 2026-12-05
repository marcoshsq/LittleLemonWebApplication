Little Lemon - Back-End Developer Capstone

Create a local MySQL database: CREATE DATABASE littlelemon CHARACTER SET utf8mb4;
Set MYSQL_USER and MYSQL_PASSWORD to your local MySQL credentials (environment variables). Optional: MYSQL_DATABASE, MYSQL_HOST, MYSQL_PORT.
Run pipenv install, pipenv run python manage.py migrate, pipenv run python manage.py runserver.
Run tests: pipenv run python manage.py test (MySQL user needs permission to create a test database).

Insomnia API paths (base URL http://127.0.0.1:8000):
GET / - HTML home page
POST /auth/users/ - JSON: {"username":"reviewer","password":"ExamplePass123!"}
POST /auth/token/login/ - same JSON; copy auth_token from response.
For protected requests use Authorization: Token YOUR_TOKEN and Content-Type: application/json.
GET, POST /restaurant/menu/ - POST JSON: {"title":"Salad","price":"10.00","inventory":5}
GET, PUT, DELETE /restaurant/menu/1/ - replace 1 with returned ID.
GET, POST /restaurant/booking/tables/ - POST JSON: {"name":"Jane","no_of_guests":2,"booking_date":"2027-01-01T19:00:00Z"}
GET, PUT, DELETE /restaurant/booking/tables/1/ - replace 1 with returned ID; PUT accepts the same fields as POST.
POST /auth/token/logout/ - authenticated request.
Local development only; do not deploy with DEBUG enabled.
