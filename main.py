from fastapi import FastAPI,Depends 
from sqlalchemy.orm import Session
from models import Expense
from database import SessionLocal,engine
import database_models

app = FastAPI()

database_models.Base.metadata.create_all(bind=engine)

def  get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
        
expenses = [
    Expense(id=1, title="Office Chair", description="For home office", amount=5000, status="Pending"),
    Expense(id=2, title="Flight Ticket", description="Business trip", amount=12000, status="Approved"),
]

# Initialize DB (optional)
def init_db():
    db = SessionLocal ()
    count = db.query(database_models.Expense).count()
    if count == 0:
        for expense in expenses:
            db.add(database_models.Expense(**expense.model_dump()))
        db.commit()

init_db()

# ROUTES

@app.get("/")
def greet():
    return "Welcome to Smart Expense Tracker!"

@app.get("/expenses")
def get_all_expenses(db: Session = Depends(get_db)):
    return db.query(database_models.Expense).all()

@app.post("/expenses")
def add_expense(expense: Expense, db: Session = Depends(get_db)):
    db.add(database_models.Expense(**expense.model_dump()))
    db.commit()
    return {"message": "Expense added successfully"}

@app.put("/expenses/{id}")
def update_expense(id: int, expense: Expense, db: Session = Depends(get_db)):
    db_expense = db.query(database_models.Expense).filter(database_models.Expense.id == id).first()
    if db_expense:
        db_expense.title = expense.title
        db_expense.description = expense.description
        db_expense.amount = expense.amount
        db_expense.status = expense.status
        db.commit()
        return {"message": "Expense updated successfully"}
    else:
        return {"error": "Expense not found"}

@app.delete("/expenses/{id}")
def delete_expense(id: int, db: Session = Depends(get_db)):
    db_expense = db.query(database_models.Expense).filter(database_models.Expense.id == id).first()
    if db_expense:
        db.delete(db_expense)
        db.commit()
        return {"message": "Expense deleted successfully"}
    return {"error": "Expense not found"}