from fastapi import FastAPI, Depends, HTTPException
from fastapi.responses import HTMLResponse
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import date

import models, schemas, crud
from database import SessionLocal, engine, Base

app = FastAPI(
    title="Finance Dashboard API",
    description="Professional backend with CRUD + Filters + Role-based access",
    version="3.0"
)

Base.metadata.create_all(bind=engine)

# DB Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# USERS (demo)
users = {
    1: {"role": "admin"},
    2: {"role": "analyst"},
    3: {"role": "viewer"}
}


# HOME UI
@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <html>
    <head>
        <style>
            body {
                font-family: Arial;
                background: linear-gradient(135deg, #667eea, #764ba2);
                color: white;
                text-align: center;
                padding-top: 100px;
            }
            .card {
                background: rgba(255,255,255,0.1);
                padding: 40px;
                border-radius: 15px;
            }
            a {
                display: inline-block;
                margin-top: 20px;
                padding: 10px 20px;
                background: white;
                color: black;
                text-decoration: none;
                border-radius: 8px;
            }
        </style>
    </head>
    <body>
        <div class="card">
            <h1>💰 Finance Dashboard API</h1>
            <p>CRUD + Filters + Role Based Access</p>
            <a href="/docs">Open API Docs</a>
        </div>
    </body>
    </html>
    """


# SAMPLE DATA
@app.on_event("startup")
def startup():
    db = SessionLocal()
    if len(db.query(models.Record).all()) == 0:
        db.add(models.Record(
            amount=1000,
            type="income",
            category="salary",
            date=date(2026, 4, 1),
            notes="sample"
        ))
        db.commit()
    db.close()


# CREATE
@app.post("/records", response_model=schemas.RecordResponse)
def create_record(
    record: schemas.RecordCreate,
    user_id: int,
    db: Session = Depends(get_db)
):
    user = users.get(user_id)
    if not user or user["role"] != "admin":
        raise HTTPException(status_code=403, detail="Only admin allowed")

    return crud.create_record(db, record)


# GET + FILTER + PAGINATION
@app.get("/records", response_model=List[schemas.RecordResponse])
def get_records(
    type: Optional[str] = None,
    category: Optional[str] = None,
    from_date: Optional[date] = None,
    to_date: Optional[date] = None,
    skip: int = 0,
    limit: int = 10,
    db: Session = Depends(get_db)
):
    query = crud.get_all_records(db)

    if type:
        query = query.filter(models.Record.type == type)

    if category:
        query = query.filter(models.Record.category == category)

    if from_date:
        query = query.filter(models.Record.date >= from_date)

    if to_date:
        query = query.filter(models.Record.date <= to_date)

    return query.offset(skip).limit(limit).all()


# UPDATE
@app.put("/records/{id}", response_model=schemas.RecordResponse)
def update_record(
    id: int,
    data: schemas.RecordCreate,
    user_id: int,
    db: Session = Depends(get_db)
):
    user = users.get(user_id)
    if not user or user["role"] != "admin":
        raise HTTPException(status_code=403, detail="Only admin allowed")

    record = crud.get_record_by_id(db, id)
    if not record:
        raise HTTPException(status_code=404, detail="Record not found")

    record.amount = data.amount
    record.type = data.type
    record.category = data.category
    record.date = data.date
    record.notes = data.notes

    db.commit()
    db.refresh(record)

    return record


# DELETE
@app.delete("/records/{id}")
def delete_record(
    id: int,
    user_id: int,
    db: Session = Depends(get_db)
):
    user = users.get(user_id)
    if not user or user["role"] != "admin":
        raise HTTPException(status_code=403, detail="Only admin allowed")

    record = crud.delete_record(db, id)
    if not record:
        raise HTTPException(status_code=404, detail="Record not found")

    return {"message": f"Record {id} deleted successfully"}


# SUMMARY
@app.get("/summary", response_model=schemas.SummaryResponse)
def summary(db: Session = Depends(get_db)):
    records = crud.get_all_records(db).all()

    income = sum(r.amount for r in records if r.type == "income")
    expense = sum(r.amount for r in records if r.type == "expense")

    return {
        "total_income": income,
        "total_expense": expense,
        "balance": income - expense
    }


# HEALTH CHECK
@app.get("/health")
def health():
    return {"status": "ok"}