from fastapi import FastAPI, HTTPException, Depends, Query
from pydantic import BaseModel, Field
from typing import Optional
from database import Base, SessionLocal, engine
from models import Note
from sqlalchemy.orm import Session
from datetime import datetime

Base.metadata.create_all(bind=engine)

app = FastAPI()

# database session dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

class NotesCreate(BaseModel):
    title: str = Field(..., min_length=1)
    content: Optional[str] = None
    category: Optional[str] = None

class NotesUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=1)
    content: Optional[str] = None
    pinned: Optional[bool] = None
    category: Optional[str] = None

class NotesResponse(BaseModel):
    id: int
    title: str
    content: Optional[str]
    pinned: bool
    category: Optional[str]
    created_at : datetime
    
    model_config = {
        "from_attributes" : True
    }


# defining endpoints
@app.get("/")
def home():
    return { "message" : "notes api is running" } 


@app.get("/notes", response_model=list[NotesResponse])
def get_notes(
        category : Optional[str] = Query(None),
        pinned : Optional[bool] = Query(None),
        limit : int = Query(10, ge=1, le=100),
        offset : int = Query(0, ge=0),
        db:Session = Depends(get_db)
    ):

    query = db.query(Note)

    if category is not None:
        query = query.filter(Note.category == category)

    if pinned is not None:
        query = query.filter(Note.pinned == pinned)

    notes =  query.offset(offset).limit(limit).all()
    return notes


@app.post("/notes",status_code=201, response_model=NotesResponse)
def create_notes(note : NotesCreate, db:Session = Depends(get_db)):
    new_note = Note(
        title = note.title,
        content = note.content,
        pinned = False,
        category = note.category
    )

    db.add(new_note)
    db.commit()
    db.refresh(new_note)

    return new_note

@app.get("/notes/{id}", response_model=NotesResponse)
def get_note(id: int, db:Session = Depends(get_db)):
     note = db.query(Note).filter(Note.id == id).first()

     if not note:
         raise HTTPException(
             status_code=404,
             detail= "SORRY, note with this id not found :("
         )
     
     return note
     
     
@app.patch("/notes/{id}", response_model=NotesResponse)
def update_notes(id: int, updates: NotesUpdate, db:Session = Depends(get_db)):
    note = db.query(Note).filter(Note.id == id).first()

    if not note:
         raise HTTPException(
             status_code=404,
             detail= "SORRY, note with this id not found :("
         )
    
    if updates.title is not None:
        note.title = updates.title
    if updates.content is not None:
        note.content = updates.content
    if updates.pinned is not None:
        note.pinned = updates.pinned
    if updates.category is not None:
        note.category = updates.category

    db.commit()
    db.refresh(note)

    return note
    

@app.delete("/notes/{id}")
def delete_notes(id: int, db:Session = Depends(get_db)):
    note = db.query(Note).filter(Note.id == id).first()

    if not note:
         raise HTTPException(
             status_code=404,
             detail= "SORRY, note with this id not found :("
         )
    
    db.delete(note)
    db.commit()
    db.refresh(note)

    return {
        "message" : "note deleted succesfully"
    }