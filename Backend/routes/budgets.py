from fastapi import APIRouter
from ..database import budgets_collection
from ..schemas import Budget
from Backend.database import budgets_collection


router = APIRouter()

@router.post("/budgets")
def add_budget(budget: Budget):
    data = budget.dict()
    data["category"] = data["category"].strip().lower()
    data["month"] = data["month"].strip()

    budgets_collection.insert_one(data)
    return {"message": "Budget saved"}

@router.get("/budgets")
def get_budgets():
    budgets = []
    for b in budgets_collection.find():
        b["_id"] = str(b["_id"])
        budgets.append(b)
    return budgets

from bson import ObjectId

@router.put("/budgets/{budget_id}")
def update_budget(budget_id: str, data: dict):
    budgets_collection.update_one(
        {"_id": ObjectId(budget_id)},
        {"$set": {"amount": data["amount"]}}
    )
    return {"message": "Budget updated"}

@router.delete("/budgets/{budget_id}")
def delete_budget(budget_id: str):
    budgets_collection.delete_one({"_id": ObjectId(budget_id)})
    return {"message": "Budget deleted"}

