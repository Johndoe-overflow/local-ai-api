from pydantic import BaseModel
from typing import Optional


class NoteCreate(BaseModel):
    title: str
    content: Optional[str] = None


class NoteUpdate(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None


class NoteResponse(BaseModel):
    id: int
    title: str
    content: Optional[str] = None

    class Config:
        from_attributes = True


class AIAskRequest(BaseModel):
    question: str


class AIAskResponse(BaseModel):
    question: str
    answer: str
