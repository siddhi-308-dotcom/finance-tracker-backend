from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from database import supabase
from models import UserRegister, UserLogin, CategoryCreate, ExpenseCreate, BudgetCreate

from auth import (
    hash_password,
    verify_password,
    create_access_token,
    verify_token
)

app = FastAPI(
    title="Finance Tracker API"
)

# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://localhost:5174"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "Finance Tracker API"}

@app.post("/register")
def register(user: UserRegister):

    existing = supabase.table("users") \
        .select("*") \
        .eq("email", user.email) \
        .execute()

    if existing.data:
        raise HTTPException(
            status_code=400,
            detail="Email already exists"
        )

    hashed = hash_password(user.password)

    data = {
        "username": user.username,
        "email": user.email,
        "password_hash": hashed
    }

    response = supabase.table("users") \
        .insert(data) \
        .execute()

    return {
        "message": "User registered successfully",
        "user": response.data
    }

@app.post("/login")
def login(user: UserLogin):

    result = supabase.table("users") \
        .select("*") \
        .eq("email", user.email) \
        .execute()

    if not result.data:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    db_user = result.data[0]

    if not verify_password(
        user.password,
        db_user["password_hash"]
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid credentials"
        )

    token = create_access_token(
        {"sub": db_user["email"]}
    )

    return {
        "access_token": token,
        "token_type": "bearer"
    }

@app.post("/categories")
def create_category(category: CategoryCreate):

    response = supabase.table("categories").insert(
        {
            "user_id": category.user_id,
            "name": category.name
        }
    ).execute()

    return response.data

@app.post("/expenses")
def create_expense(expense: ExpenseCreate):

    response = supabase.table("expenses").insert(
        {
            "user_id": expense.user_id,
            "category_id": expense.category_id,
            "amount": expense.amount,
            "description": expense.description,
            "expense_date": expense.expense_date
        }
    ).execute()

    return response.data

@app.get("/expenses")
def get_expenses():

    response = supabase.table("expenses").select("*").execute()

    return response.data

@app.post("/budgets")
def create_budget(budget: BudgetCreate):

    data = {
        "user_id": budget.user_id,
        "month": budget.month,
        "amount": budget.amount
    }

    response = supabase.table(
        "budgets"
    ).insert(data).execute()

    return response.data

@app.get("/budgets")
def get_budgets():

    response = supabase.table(
        "budgets"
    ).select("*").execute()

    return response.data

@app.get("/categories")
def get_categories():

    response = supabase.table(
        "categories"
    ).select("*").execute()

    return response.data

@app.get("/me")
def get_me(token: str):

    email = verify_token(token)

    user = supabase.table(
        "users"
    ).select("*").eq(
        "email",
        email
    ).execute()

    return user.data

@app.get("/reports/monthly")
def monthly_report(user_id: str):

    response = supabase.table(
        "expenses"
    ).select("*").eq(
        "user_id",
        user_id
    ).execute()

    return response.data

@app.get("/reports/budget-summary")
def budget_summary(user_id: str):

    expenses = supabase.table(
        "expenses"
    ).select("amount").eq(
        "user_id",
        user_id
    ).execute()

    budgets = supabase.table(
        "budgets"
    ).select("amount").eq(
        "user_id",
        user_id
    ).execute()

    total_expense = sum(
        item["amount"]
        for item in expenses.data
    )

    total_budget = sum(
        item["amount"]
        for item in budgets.data
    )

    return {
        "total_budget": total_budget,
        "total_expense": total_expense,
        "remaining": total_budget - total_expense
    }

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "Finance Tracker API"}


from fastapi import FastAPI

app = FastAPI(
    title="Finance Tracker API",
    description="Personal Finance Tracker Backend",
    version="1.0.0"
)

@app.get("/")
def root():
    return {"message": "Finance Tracker API"}

@app.get("/expenses")
def get_expenses():
    return [
        {"id": 1, "title": "Food", "amount": 500},
        {"id": 2, "title": "Travel", "amount": 1000}
    ]