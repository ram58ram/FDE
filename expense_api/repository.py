

"""
get_all_expenses()        list of dicts, ordered by id
     get_expense(expense_id)   one dict, or None
     add_expense(expense)      INSERT ... RETURNING *, returns the dict
     delete_expense(expense_id)  True if a row was deleted, else False


"""
import json
from database import get_connection

conn = get_connection()

def get_all_expenses():
    with conn.cursor() as cursor:
        cursor.execute("SELECT * FROM expenses ORDER BY id")
        expenses = cursor.fetchall()
    return expenses

def get_expense(expense_id):
    with conn.cursor() as cursor:
        cursor.execute("SELECT * FROM expenses WHERE id = %s", (expense_id,))
        expense = cursor.fetchone()
    return expense

def add_expense(expense):
    with conn.cursor() as cursor:
        cursor.execute(
            "INSERT INTO expenses (id,employee, category, amount, status) VALUES (%s,%s, %s, %s, %s) RETURNING *",
            (expense['id'], expense['employee'], expense['category'], expense['amount'], expense['status'])
        )
        new_expense = cursor.fetchone()
        conn.commit()
    return new_expense

def delete_expense(expense_id):
    with conn.cursor() as cursor:
        cursor.execute("DELETE FROM expenses WHERE id = %s RETURNING *", (expense_id,))
        deleted_expense = cursor.fetchone()
        conn.commit()
    return deleted_expense is not None

def update_expense(expense_id, updated_expense):
    with conn.cursor() as cursor:
        cursor.execute(
            "UPDATE expenses SET employee = %s, category = %s, amount = %s, status = %s WHERE id = %s RETURNING *",
            (updated_expense['employee'], updated_expense['category'], updated_expense['amount'], updated_expense['status'], expense_id)
        )
        updated_row = cursor.fetchone()
        conn.commit()
    return updated_row