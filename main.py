
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database import engine, Base, get_db
import models
import crud
import schemas
import httpx
import subprocess

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Local AI CRUD API",
    version="1.0.0"
)


def get_ollama_url():
    win_ip = subprocess.check_output(
        "ip route | awk '/default/ {print $3}'",
        shell=True,
        text=True
    ).strip()

    return f"http://{win_ip}:11434/api/generate"


@app.get("/")
def home():
    return {"message": "Local AI CRUD API is running!"}


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/notes", response_model=schemas.NoteResponse, status_code=201)
def create_note(note: schemas.NoteCreate, db: Session = Depends(get_db)):
    return crud.create_note(db, note)


@app.get("/notes", response_model=list[schemas.NoteResponse])
def read_notes(db: Session = Depends(get_db)):
    return crud.get_notes(db)


@app.get("/notes/{note_id}", response_model=schemas.NoteResponse)
def read_note(note_id: int, db: Session = Depends(get_db)):
    note = crud.get_note(db, note_id)
    if not note:
        raise HTTPException(status_code=404, detail="Note not found")
    return note


@app.put("/notes/{note_id}", response_model=schemas.NoteResponse)
def update_note(note_id: int, data: schemas.NoteUpdate, db: Session = Depends(get_db)):
    note = crud.update_note(db, note_id, data)
    if not note:
        raise HTTPException(status_code=404, detail="Note not found")
    return note


@app.delete("/notes/{note_id}")
def remove_note(note_id: int, db: Session = Depends(get_db)):
    note = crud.delete_note(db, note_id)
    if not note:
        raise HTTPException(status_code=404, detail="Note not found")
    return {"message": "Note deleted successfully"}


@app.post("/ai/ask", response_model=schemas.AIAskResponse)
def ask_ai(request: schemas.AIAskRequest, db: Session = Depends(get_db)):

    question = request.question.strip()

    if not question:
        raise HTTPException(status_code=422, detail="Question cannot be empty")

    try:
        response = httpx.post(
            get_ollama_url(),
            json={
                "model": "llama3.2:1b",
                "prompt": question,
                "stream": False
            },
            timeout=120.0
        )

        response.raise_for_status()
        answer = response.json()["response"]

    except httpx.TimeoutException:
        raise HTTPException(status_code=504, detail="Ollama request timed out")

    except httpx.HTTPError:
        raise HTTPException(status_code=502, detail="Ollama connection failed")

    crud.save_ai_conversation(db, question, answer)

    return {
        "question": question,
        "answer": answer
    }
@app.get("/ai/history")
def read_ai_history(db: Session = Depends(get_db)):
    return crud.get_ai_history(db)
