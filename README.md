
# Local AI CRUD API

A backend application built using FastAPI, SQLite, SQLAlchemy, and Ollama. It provides REST APIs for note management and integrates a locally running Llama model for AI-powered question answering.

## Features

- Create, read, update and delete notes.
- Local AI integration using Ollama.
- AI question and answer history stored in SQLite.
- REST API documentation using Swagger UI.
- Linux systemd service management.
- Automatic service restart after process termination.
- Service logs through journalctl.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| FastAPI | REST API framework |
| Uvicorn | ASGI server |
| SQLite | Database |
| SQLAlchemy | Database ORM |
| Pydantic | Data validation |
| Ollama | Local AI model runtime |
| Llama 3.2 1B | Language model |
| HTTPX | HTTP communication |
| systemd | Linux service management |

## Project Structure

```text
local-ai-api/
├── main.py
├── database.py
├── models.py
├── schemas.py
├── crud.py
├── test_ollama.py
├── notes.db
├── README.md
└── venv/
```

## Installation and Execution

### 1. Clone the repository

```bash
git clonehttps://github.com/Johndoe-overflow/local-ai-api.git
cd local-ai-crud-api
```

### 2. Create virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install fastapi "uvicorn[standard]" sqlalchemy httpx
```

### 4. Start the API

```bash
uvicorn main:app --reload
```

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | / | API welcome message |
| GET | /health | Health check |
| POST | /notes | Create note |
| GET | /notes | Retrieve all notes |
| GET | /notes/{note_id} | Retrieve a note |
| PUT | /notes/{note_id} | Update a note |
| DELETE | /notes/{note_id} | Delete a note |
| POST | /ai/ask | Ask local AI |
| GET | /ai/history | Retrieve AI history |

## API Documentation

After starting the server, open:

http://localhost:8000/docs

## Linux Service Management

```bash
sudo systemctl start local-ai-api
sudo systemctl stop local-ai-api
sudo systemctl restart local-ai-api
sudo systemctl status local-ai-api
```

View service logs:

```bash
sudo journalctl -u local-ai-api -n 50 --no-pager
```

## Database

SQLite stores notes and AI conversations in `notes.db`.

## Future Improvements

- Authentication and authorization.
- Automated API testing.
- Improved error handling.
- Configurable AI model settings.
- Production deployment and security.

## Author

Developed as a backend development internship project.
