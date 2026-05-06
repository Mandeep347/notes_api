from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from app  import models, schemas, crud
from app.database import SessionLocal, engine

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()

@app.post("/notes", response_model=schemas.NoteResponse)
def create_note(
    note: schemas.NoteCreate,
    db: Session = Depends(get_db)
):
    return crud.create_note(db, note)

@app.get("/notes")
def get_notes(db: Session = Depends(get_db)):
    return crud.get_notes(db)

@app.get("/notes/{note_id}")
def get_note(
    note_id:int,
    db: Session = Depends(get_db)
):
    note = crud.get_note(db, note_id)

    if not note:
        raise HTTPException(
            status_code=404,
            detail="Note not found"
        )
    return note

@app.delete("/notes/{note_id}")
def delete_note(
    note_id: int,
    db: Session = Depends(get_db)
):
    note = crud.delete_note(db, note_id)

    if not note:
        raise HTTPException(
            status_code=404,
            detail="Note not  found"
        )
    
    return {"message": "Deleted successfully"}


@app.put("/notes/{note_id}")
def update_note(
    note_id: int,
    updated_note: schemas.NoteCreate,
    db: Session = Depends(get_db)
):
    note = get_note(note_id, db)
    if not note:
        raise HTTPException(
            status_code=404,
            detail="Note not found"
        )
    note.title = updated_note.title
    note.content = updated_note.content
    note.tags = updated_note.tags

    db.commit()
    db.refresh(note)

    return note
