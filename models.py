from pydantic import BaseModel, EmailStr
from typing import Optional

class UserRegister(BaseModel):
    username: str
    email: EmailStr
    password: str

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class CategoryCreate(BaseModel):
    user_id: str
    name: str

class ExpenseCreate(BaseModel):
    user_id: str
    category_id: str
    amount: float
    description: Optional[str] = None
    expense_date: str

class BudgetCreate(BaseModel):
    user_id: str
    month: str
    amount: float