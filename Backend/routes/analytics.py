from fastapi import APIRouter
from Backend.database import expenses_collection, budgets_collection
from collections import defaultdict
from Backend.database import expenses_collection, budgets_collection


router = APIRouter()

# CATEGORY SUMMARY
@router.get("/analytics/category-summary")
def category_summary():
    summary = defaultdict(float)

    for expense in expenses_collection.find():
        summary[expense["category"]] += expense["amount"]

    return summary


# MONTHLY SUMMARY
@router.get("/analytics/monthly-summary")
def monthly_summary():
    monthly = defaultdict(float)

    for expense in expenses_collection.find():
        date = expense["date"]
        month = str(date)[:7]  # YYYY-MM
        monthly[month] += expense["amount"]

    return monthly

@router.get("/analytics/alerts/{month}")
def overspending_alerts(month: str):
    alerts = []

    budgets = {}
    for b in budgets_collection.find():
        if b.get("month") == month:
            budgets[b["category"].lower()] = b["amount"]

    spending = {}
    for e in expenses_collection.find():
        date = str(e.get("date", ""))
        if month in date:
            category = e["category"].lower()
            spending[category] = spending.get(category, 0) + e["amount"]

    for category, budget in budgets.items():
        spent = spending.get(category, 0)

        if spent > budget:
            percent = round(((spent - budget) / budget) * 100, 1)
            alerts.append({
                "category": category,
                "status": "over",
                "spent": spent,
                "budget": budget,
                "percent": percent,
                "message": f"{category.capitalize()} exceeded by {percent}%"
            })
        else:
            alerts.append({
                "category": category,
                "status": "ok",
                "spent": spent,
                "budget": budget,
                "percent": 0,
                "message": f"{category.capitalize()} is within budget"
            })

    return alerts


@router.get("/analytics/category-monthly/{month}")
def category_monthly(month: str):
    summary = {}

    expenses = expenses_collection.find()

    for e in expenses:
        date = str(e.get("date", ""))  # safe conversion

        if month in date:  # 👈 robust match
            category = e.get("category", "").strip().lower()
            amount = e.get("amount", 0)

            summary[category] = summary.get(category, 0) + amount

    return summary


@router.get("/analytics/budget-vs-actual/{month}")
def budget_vs_actual(month: str):
    result = {}

    # 1. Load budgets
    for b in budgets_collection.find():
        category = b["category"].strip().lower()
        result[category] = {
            "budget": b["amount"],
            "spent": 0
        }

    # 2. Sum expenses for selected month
    for e in expenses_collection.find():
        date = str(e.get("date", ""))

        if month in date:
            category = e["category"].strip().lower()
            amount = e["amount"]

            if category not in result:
                result[category] = {"budget": 0, "spent": 0}

            result[category]["spent"] += amount

    return result

@router.get("/analytics/alerts/{month}")
def overspending_alerts(month: str):
    alerts = []

    # Load budgets for the month
    budgets = {}
    for b in budgets_collection.find():
        if b.get("month") == month:
            category = b["category"].strip().lower()
            budgets[category] = b["amount"]

    # Sum expenses for the month
    spending = {}
    for e in expenses_collection.find():
        date = str(e.get("date", ""))
        if month in date:
            category = e["category"].strip().lower()
            amount = e["amount"]
            spending[category] = spending.get(category, 0) + amount

    # Compare spending vs budget
    for category, budget_amount in budgets.items():
        spent = spending.get(category, 0)

        if spent > budget_amount:
            alerts.append({
                "category": category,
                "status": "over",
                "message": f"{category.capitalize()} budget exceeded by ₹{spent - budget_amount}"
            })
        else:
            alerts.append({
                "category": category,
                "status": "ok",
                "message": f"{category.capitalize()} is within budget"
            })

    return alerts
@router.get("/analytics/budget-vs-actual/{month}")
def budget_vs_actual(month: str):
    result = {}

    # Load budgets for selected month
    for b in budgets_collection.find():
        if b.get("month") == month:
            category = b["category"].strip().lower()
            result[category] = {
                "budget": b["amount"],
                "spent": 0
            }

    # Sum expenses for selected month
    for e in expenses_collection.find():
        date = str(e.get("date", ""))
        if month in date:
            category = e["category"].strip().lower()
            amount = e["amount"]

            if category not in result:
                result[category] = {
                    "budget": 0,
                    "spent": 0
                }

            result[category]["spent"] += amount

    return result


