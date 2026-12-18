from pydantic import BaseModel, Field
from typing import Literal

"""
Write models.py with a Pydantic model called Expense:

  id        int, required
  employee  optional text, default None
  category  text, required
  amount    number, must be greater than 0
  status    text, default "PENDING"
"""
class Expense(BaseModel):
    id: int = Field(..., description="Unique identifier for the expense")
    employee: str = Field(default=None, description="Name of the employee associated with the expense")
    category: Literal["TRAVEL", "MEALS", "EQUIPMENT", "TRAINING"] = Field(..., description="Category of the expense")
    amount: float = Field(..., gt=0, description="Amount of the expense, must be greater than 0")
    status: str = Field(default="PENDING", description="Status of the expense, default is 'PENDING'")