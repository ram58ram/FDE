##inserting rows into expenses.json file from string to validate pydantic model
import json
from model import Expense

def insert_rows_from_string_to_json(string_data):
    
    try:
        # Parse the string data into a list of dictionaries
        expenses_list = json.loads(string_data)
        
        # Validate each expense using the Expense model
        validated_expenses = []
        for expense_data in expenses_list:
            expense = Expense(**expense_data)  # This will raise a ValidationError if invalid
            validated_expenses.append(expense.model_dump())
        
        # Write the validated expenses to the JSON file
        with open("expenses.json", 'w') as file:
            json.dump(validated_expenses, file, indent=4)
        
        return {"message": "Expenses inserted successfully."}
    
    except json.JSONDecodeError:
        return {"error": "Invalid JSON format."}
    except Exception as e:
        return {"error": str(e)}
    