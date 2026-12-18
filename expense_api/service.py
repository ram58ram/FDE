from load_csv import read_json_data

"""
Check in this order. The first rule that matches wins.

  1. No employee name                      INVALID
  2. amount greater than 50000             FINANCE_REVIEW
  3. amount 10000 or more                  MANAGER_REVIEW
  4. category EQUIPMENT and amount 5000
     or more                               MANAGER_REVIEW
  5. anything else                         AUTO_APPROVE

Watch the boundaries:
  - exactly 50000 is MANAGER_REVIEW (not FINANCE_REVIEW)
  - exactly 10000 is MANAGER_REVIEW
  - EQUIPMENT 5000 is MANAGER_REVIEW but EQUIPMENT 4999.99 is AUTO_APPROVE

"""

"""
Write service.py. No file access, no database, no FastAPI in this file.

  determine_approval(expense)
      takes one expense dict, returns one of
      INVALID, FINANCE_REVIEW, MANAGER_REVIEW, AUTO_APPROVE.
      It must RETURN the value, not print it.

  with_approval(expense)
      returns a copy of the dict with an "approval" key added.

  summarize(expenses)
      takes a list of expense dicts and returns:
        {
          "total_claims": <int>,
          "total_amount": <float, rounded to 2 decimals>,
          "by_approval": {"AUTO_APPROVE": n, "MANAGER_REVIEW": n,
                          "FINANCE_REVIEW": n, "INVALID": n},
          "by_category": {"TRAVEL": amount, "MEALS": amount, ...}
        }
      (by_category holds the sum of amounts for each category.)
"""

def determine_approval(expense):
    if not expense.get("employee"):
        return "INVALID"
    amount = expense.get("amount", 0)
    category = expense.get("category", "")
    
    if amount > 50000:
        return "FINANCE_REVIEW"
    elif amount >= 10000:
        return "MANAGER_REVIEW"
    elif category == "EQUIPMENT" and amount >= 5000:
        return "MANAGER_REVIEW"
    else:
        return "AUTO_APPROVE"

def with_approval(expense):
    expense_copy = expense.copy()
    expense_copy["approval"] = determine_approval(expense)
    return expense_copy

def with_approvals(expenses):
    return [with_approval(expense) for expense in expenses]

def summarize(expenses):
    summary = {
        "total_claims": len(expenses),
        "total_amount": round(sum(expense.get("amount", 0) for expense in expenses), 2),
        "by_approval": {"AUTO_APPROVE": 0, "MANAGER_REVIEW": 0, "FINANCE_REVIEW": 0, "INVALID": 0},
        "by_category": {}
    }

    for expense in expenses:
        approval = determine_approval(expense)
        summary["by_approval"][approval] += 1

        category = expense.get("category", "")
        amount = expense.get("amount", 0)
        summary["by_category"][category] = summary["by_category"].get(category, 0) + amount

    return summary

print(summarize(read_json_data()))