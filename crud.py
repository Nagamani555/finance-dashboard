from sqlalchemy.orm import Session
import models


def create_record(db: Session, record):
    db_record = models.Record(**record.dict())
    db.add(db_record)
    db.commit()
    db.refresh(db_record)
    return db_record


def get_all_records(db: Session):
    return db.query(models.Record)


def get_record_by_id(db: Session, record_id: int):
    return db.query(models.Record).filter(models.Record.id == record_id).first()


def delete_record(db: Session, record_id: int):
    record = get_record_by_id(db, record_id)
    if record:
        db.delete(record)
        db.commit()
    return record