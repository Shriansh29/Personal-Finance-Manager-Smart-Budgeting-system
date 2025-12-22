from fastapi import APIRouter
from Backend.database import expenses_collection
from Backend.schemas import Expense
from bson import ObjectId
from Backend.database import expenses_collection


router = APIRouter()  # ✅ THIS WAS MISSING

@router.post("/expenses")
def add_expense(expense: Expense):
    expenses_collection.insert_one(expense.dict())
    return {"message": "Expense added successfully"}

@router.get("/expenses")
def get_expenses():
    expenses = []
    for e in expenses_collection.find():
        e["_id"] = str(e["_id"])
        expenses.append(e)
    return expenses

@router.delete("/expenses/{expense_id}")
def delete_expense(expense_id: str):
    expenses_collection.delete_one({"_id": ObjectId(expense_id)})
    return {"message": "Expense deleted"}

@router.put("/expenses/{expense_id}")
def update_expense(expense_id: str, expense: Expense):
    expenses_collection.update_one(
        {"_id": ObjectId(expense_id)},
        {"$set": expense.dict()}
    )
    return {"message": "Expense updated"}
