from sqlalchemy.orm import Session
from app import models, schemas


def create_note(db: Session, note:schemas.NoteCreate):
    db_note = models.Note(
        title = note.title,
        content = note.content,
        tags = note.tags
    )

    db.add(db_note)
    db.commit()
    db.refresh(db_note)

    return db_note

def get_notes(db: Session):
    return db.query(models.Note).all()

def get_note(db: Session, note_id: int):
    return db.query(models.Note).filter(
        models.Note.id == note_id
    ).first()

def delete_note(db: Session, note_id: int):
    note = get_note(db, note_id)

    if note:
        db.delete(note)
        db.commit()

    return note