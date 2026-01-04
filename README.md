# Superheroes API

A Flask API for tracking heroes and their superpowers.

## Setup

1.  **Clone the repository**.
2.  **Install dependencies**:
    ```bash
    pipenv install
    # OR
    pip install flask flask-sqlalchemy flask-migrate sqlalchemy-serializer flask-restful flask-mail
    ```
3.  **Initialize Database**:
    ```bash
    flask db init
    flask db migrate -m "Initial migration"
    flask db upgrade
    ```
4.  **Seed Data**:
    ```bash
    python seed.py
    ```
5.  **Run the Server**:
    ```bash
    python app.py
    ```

## Features

- **Heroes**: List all heroes and get details for specific heroes.
- **Powers**: List all powers, get details, and update descriptions.
- **HeroPowers**: Create associations between heroes and powers with specific strengths.

## API Endpoints

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/heroes` | List all heroes |
| `GET` | `/heroes/:id` | Get hero details with powers |
| `GET` | `/powers` | List all powers |
| `GET` | `/powers/:id` | Get power details |
| `PATCH` | `/powers/:id` | Update power description |
| `POST` | `/hero_powers` | Create a new hero-power association |

## Models

- **Hero**: Represents a superhero.
- **Power**: Represents a superpower.
- **HeroPower**: Join table connecting Hero and Power with a strength rating.




