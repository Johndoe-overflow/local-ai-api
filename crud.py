from sqlalchemy.orm import Session
from models import Note, AIConversation
from schemas import NoteCreate, NoteUpdate


def create_note(db: Session, note: NoteCreate):
    db_note = Note(**note.model_dump())
    db.add(db_note)
    db.commit()
    db.refresh(db_note)
    return db_note


def get_notes(db: Session):
    return db.query(Note).all()


def get_note(db: Session, note_id: int):
    return db.query(Note).filter(Note.id == note_id).first()


def update_note(db: Session, note_id: int, data: NoteUpdate):
    note = get_note(db, note_id)

    if note:
        for key, value in data.model_dump(exclude_unset=True).items():
            setattr(note, key, value)

        db.commit()
        db.refresh(note)

    return note


def delete_note(db: Session, note_id: int):
    note = get_note(db, note_id)

    if note:
        db.delete(note)
        db.commit()

    return note
def save_ai_conversation(db: Session, question: str, answer: str):
    conversation = AIConversation(
        question=question,
        answer=answer
    )

    db.add(conversation)
    db.commit()
    db.refresh(conversation)

    return conversation
def save_ai_conversation(db: Session, question: str, answer: str):
    conversation = AIConversation(
        question=question,
        answer=answer
    )

    db.add(conversation)
    db.commit()
    db.refresh(conversation)

    return conversation
def get_ai_history(db: Session):
    return db.query(AIConversation).order_by(
        AIConversation.id.desc()
    ).all()
