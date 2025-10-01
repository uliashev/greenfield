# bnpl

## Installation

### Using Docker
1. Ensure you have Docker and Docker Compose installed.
2. Build and start the containers:
   ```sh
   docker-compose up --build
   ```


## Running the Project

### With Docker
- Start the application:
  ```sh
  docker-compose up
  ```

### Locally
- Apply migrations:
  ```sh
  python manage.py migrate
  ```
- Run the development server:
  ```sh
  python manage.py runserver
  ```

## Additional Commands
- Run tests:
  ```sh
  pytest
  ```

## Environment Configuration

Before running the project, create a `.env` file in the project root. You can use `env.example` as a template:

```
cp env.example .env
```

Edit the `.env` file with your own secret key and settings as needed.

## Project Structure
- `apps/` - Main Django apps (debt, plans, refunds, users)
- `config/` - Django project configuration
- `core/` - Core utilities and models

---

## API Documentation
- Swagger UI is available at: [http://127.0.0.1:8000/api/docs#/](http://127.0.0.1:8000/api/docs#/)

For more details, see documentation in each app folder.
