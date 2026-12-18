import json
from database import get_connection

#placeholder for writing to json,reading from json, updating json, deleting from json
#methods for CRUD operations on JSON data
#read single invoice and all invoices from JSON file


conn = get_connection()

def write_expense_to_db(expense):
    with conn.cursor() as cursor:
        cursor.execute("INSERT INTO expenses (id, employee, category, amount, status) VALUES (%s, %s, %s, %s, %s)", 
                       (expense['id'], expense['employee'], expense['category'], expense['amount'], expense['status']))
        conn.commit()

"""
read data/expenses.json and INSERT each record into the
   expenses table. Use %s placeholders. Never build SQL with an
   f-string. Running it twice should not create duplicates (clear
   the table first, or skip rows that already exist).

"""
import os
import dotenv

dotenv.load_dotenv("./.env")

JSON_FILE = os.getenv("JSON_FILE_PATH")
def load_expenses_from_json_to_db():
    with open(JSON_FILE, 'r') as file:
        expenses = json.load(file)
        for expense in expenses:
            write_expense_to_db(expense)

load_expenses_from_json_to_db()