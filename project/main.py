import mysql.connector

conn = mysql.connector.connect(
    host="gateway01.ap-southeast-1.prod.aws.tidbcloud.com",
    user="2LsPYaoEDwniBeg.root",
    password="TKVl5SmRT8dZB3Rs",
    database="bank_db",
    port=4000,
    ssl_verify_cert=False,
    ssl_verify_identity=False
)
cursor = conn.cursor()
print("Connected!")






import json
import os
import random
from typing import Optional
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="FinCore API")

USERS_FILE = "accounts.json"       # accounts ke liye user details
BANK_ACCOUNTS_FILE = "bank_accounts.json"  # Naye bank accounts no. ke liye

# ---------- Helper Functions ----------
def load_json(file_path):
    if not os.path.exists(file_path):
        return {}
    with open(file_path, "r") as f:
        return json.load(f)

def save_json(file_path, data):
    with open(file_path, "w") as f:
        json.dump(data, f, indent=4)

def generate_account_number(existing_accounts: dict) -> str:
    while True:
        acc_num = "AC" + str(random.randint(10000000, 99999999))
        if acc_num not in existing_accounts:
            return acc_num

# ---------- Request Models ----------
class RegisterData(BaseModel):
    name: str
    email: str
    phone_No: str
    password: str
    city: str

class LoginData(BaseModel):
    identifier: str  # Email ya Phone Number
    password: str

class CreateAccountData(BaseModel):
    owner_email: str
    account_type: str = "Savings"
    balance: float = 0.0

class UpdateAccountData(BaseModel):
    account_type: Optional[str] = None
    balance: Optional[float] = None
    status: Optional[str] = None

# ---------- Home ----------
@app.get("/")
def home():
    return {"message": "Welcome to FinCore API"}

# ---------- 1. Authentication APIs ----------
@app.post("/register", tags=["Authentication"])
def register(user: RegisterData):
    users = load_json(USERS_FILE)
    for details in users.values():
        if user.email == details.get("email") or user.phone_No == str(details.get("phone_No")):
            raise HTTPException(status_code=400, detail="User already registered!")

    users[user.name] = {
        "email": user.email,
        "phone_No": user.phone_No,
        "password": user.password,
        "city": user.city,
        "is_login": False
    }
    save_json(USERS_FILE, users)
    return {"message": "User registered successfully!"}

@app.post("/login", tags=["Authentication"])
def login(credentials: LoginData):
    users = load_json(USERS_FILE)
    for name, details in users.items():
        if credentials.identifier == details.get("email") or credentials.identifier == str(details.get("phone_No")):
            if credentials.password == details.get("password"):
                users[name]["is_login"] = True
                save_json(USERS_FILE, users)
                return {
                    "message": "Logged In Successfully!",
                    "is_login": True,
                    "name": name,
                    "email": details.get("email"),
                    "city": details.get("city")
                }
            raise HTTPException(status_code=401, detail="Invalid Password!")
    raise HTTPException(status_cod=404, detail="User not found! Please /register first.")

@app.post("/logout", tags=["Authentication"])
def logout(email: str):
    users = load_json(USERS_FILE)
    for name, details in users.items():
        if details.get("email") == email:
            users[name]["is_login"] = False
            save_json(USERS_FILE, users)
            return {"message": "Logged out successfully!", "is_login": False}
    raise HTTPException(status_code=404, detail="User not found!")

# ---------- 2. Accounts APIs ----------
@app.post("/accounts", tags=["Accounts"])
def create_account(data: CreateAccountData):
    users = load_json(USERS_FILE)  
    
    
    found_user = None
    found_name = None
    for name, details in users.items():
        if details.get("email") == data.owner_email:
            found_user = details
            found_name = name
            break

    
    if not found_user:
        raise HTTPException(
            status_code=404, 
            detail="User not found! Pehle /register se account banayein."
        )

    
    accounts = load_json(BANK_ACCOUNTS_FILE)
    acc_id = generate_account_number(accounts)
    
    accounts[acc_id] = {
        "account_id": acc_id,
        "owner_name": found_name,
        "owner_email": data.owner_email,
        "phone_No": found_user.get("phone_No"),
        "city": found_user.get("city"),
        "account_type": data.account_type,
        "balance": data.balance,
        
    }
    save_json(BANK_ACCOUNTS_FILE, accounts)
    return {
        "message": "Account created successfully!", 
        "account": accounts[acc_id]
    }

@app.get("/accounts", tags=["Accounts"])
def get_all_accounts():
    return load_json(BANK_ACCOUNTS_FILE)

@app.get("/accounts/{id}", tags=["Accounts"])
def get_account(id: str):
    accounts = load_json(BANK_ACCOUNTS_FILE)
    if id not in accounts:
        raise HTTPException(status_code=404, detail="Account not found!")
    return accounts[id]

@app.put("/accounts/{id}", tags=["Accounts"])
def update_account(id: str, data: UpdateAccountData):
    accounts = load_json(BANK_ACCOUNTS_FILE)
    if id not in accounts:
        raise HTTPException(status_code=404, detail="Account not found!")
    if data.account_type is not None:
        accounts[id]["account_type"] = data.account_type
    if data.balance is not None:
        accounts[id]["balance"] = data.balance
    if data.status is not None:
        accounts[id]["status"] = data.status
    save_json(BANK_ACCOUNTS_FILE, accounts)
    return {"message": "Account updated successfully!", "account": accounts[id]}

@app.delete("/accounts/{id}", tags=["Accounts"])
def delete_account(id: str):
    accounts = load_json(BANK_ACCOUNTS_FILE)
    if id not in accounts:
        raise HTTPException(status_code=404, detail="Account not found!")
    deleted = accounts.pop(id)
    save_json(BANK_ACCOUNTS_FILE, accounts)
    return {"message": "Account closed/deleted successfully!", "deleted_account": deleted}