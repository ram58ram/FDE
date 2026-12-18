

"""
It must have no open(), no import json and no SQL.
It only takes requests, asks the storekeeper and the chef, and replies.

  GET    /expenses          every expense with its "approval" added
  GET    /expenses/{id}     one expense with "approval"
                            404 if it does not exist
  POST   /expenses          body is an Expense (with its own id)
                            saves it, returns it with "approval"
                            400 if the id already exists
                            422 automatically for a bad body
  DELETE /expenses/{id}     200 {"deleted": id}, or 404 if missing
  GET    /summary           the result of service.summarize(...)

"""

from fastapi import FastAPI, HTTPException,Query
from models import Expense
from repository import get_all_expenses,get_expense,add_expense,delete_expense,update_expense
from service import summarize, with_approval, with_approvals
from typing import Optional

app = FastAPI()

"""
@app.get("/expenses")
def read_all_expenses(): 
    print("from read_all_expenses get method: ")   
    expenses = get_all_expenses()
    return with_approvals(expenses)

"""

#Add GET /expenses?approval=MANAGER_REVIEW to filter the list
@app.get("/expenses")
def read_expenses_with_approval(approval: Optional[str] = Query(default=None)):
    expenses = with_approvals(get_all_expenses())
    if approval:
        filtered_expenses = [expense for expense in expenses if expense["approval"] == approval]
        return filtered_expenses
    else:
        return with_approvals(expenses)

@app.get("/expenses/{expense_id}")
def read_expense(expense_id: int):
    expense = get_expense(expense_id)
    if expense:
        return with_approval(expense)        
    else:
        raise HTTPException(status_code=404, detail="Expense not found")
    
@app.post("/expenses")
def create_expense(expense: Expense):   
    # Check if the expense already exists
    existing_expense = get_expense(expense.id)
    if existing_expense:
        raise HTTPException(status_code=400, detail="Expense with this ID already exists")
    
    # Add the new expense to the database
    added_expense = add_expense(expense.model_dump())
    return with_approval(added_expense)

@app.delete("/expenses/{expense_id}")
def delete_expense_route(expense_id: int):
    deleted = delete_expense(expense_id)
    if deleted:
        return {"deleted": expense_id}
    else:
        raise HTTPException(status_code=404, detail="Expense not found")

@app.get("/summary")
def get_summary():
    # Call the summarize function from the service
    summary = summarize(get_all_expenses())
    return {"summary": summary}
"""PUT /expenses/{id} that updates employee, category, amount
    and status with UPDATE ... WHERE id = %s (404 if no row).
"""
@app.put("/expenses/{expense_id}")
def update_expense_end_point(expense_id: int, updated_expense: Expense):
    existing_expense = get_expense(expense_id)
    if not existing_expense:
        raise HTTPException(status_code=404, detail="Expense not found")
    
    # Update the existing expense with the new data
    updated_data = updated_expense
    existing_expense.update(updated_data)
    
    # Save the updated expense back to the database
    update_expense(expense_id, existing_expense)  # Assuming update_expense can update if the ID exists
    
    return with_approval(existing_expense)
