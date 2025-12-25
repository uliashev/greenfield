# BNPL Service

This repository serves as a Greenfield starter for a new Django project ("BNPL").

## Features

- **Django 5 & Django Ninja**: Fast, type-safe API with automatic documentation.
- **PostgreSQL**: Production-grade database.
- **Docker**: Containerized environment for development and production.
- **Pydantic**: Robust settings and data validation.
- **UUIDv7**: Time-sortable unique identifiers for models.
- **Gunicorn**: Production WSGI server.
- **CORS Headers**: Configured for frontend integration.
- **Request ID**: Middleware to track requests through logs.

## Getting Started

### Prerequisites

- Python 3.12+
- Docker & Docker Compose
- `uv` (recommended for dependency management)

### Local Development

1.  **Clone the repository:**
    ```bash
    git clone <repository_url>
    cd bnpl
    ```

2.  **Set up environment variables:**
    Copy `.env.local` or create your own `.env` file if needed.
    ```bash
    # Ensure .env.local exists and has correct DB settings for local run
    ```

3.  **Install dependencies:**
    ```bash
    uv pip install -e .
    # Or with pip:
    # pip install -e .
    ```

4.  **Run Migrations:**
    ```bash
    python manage.py migrate
    ```

5.  **Run Server:**
    ```bash
    python manage.py runserver
    ```

### Docker Development

1.  **Build and Run:**
    ```bash
    docker-compose up --build
    ```
    This uses `.env.docker` by default and runs the development server (`runserver`).

2.  **Access API:**
    - API: `http://localhost:8000/api/`
    - Docs: `http://localhost:8000/api/docs`

### Production

The `Dockerfile` is configured to run with `gunicorn` by default.

1.  **Build Image:**
    ```bash
    docker build -t bnpl-app .
    ```

2.  **Run Container:**
    ```bash
    docker run -p 8000:8000 --env-file .env.docker bnpl-app
    ```

## Testing

Run tests using `pytest`:

```bash
pytest
```

## Project Structure

- `apps/`: Django apps containing business logic.
- `core/`: Core functionality, base models, utilities.
- `config/`: Project configuration (settings, URLs, WSGI).
