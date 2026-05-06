from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/Products")
def get_products():
    return [
        {"name": "Laptop", "Price": 100000},
        {"name": "Phone", "Price": 10000},
        {"name": "Earphone", "Price": 3000}
    ]

class LoginRequest(BaseModel):
    username: str
    password: str

@app.post("/login")
def login(data: LoginRequest):
    if data.username == "admin" and data.password == "admin123":
        return {
            "UserStatus": 1,
            "UserRole": "Admin",
            "UserPendingTask": 1
        }
    if data.username == "student" and data.password == "student123":
        return {
            "UserStatus": 1,
            "UserRole": "3",
            "UserPendingTask": 5
        }
    if data.username == "staff" and data.password == "staff123":
        return {
            "UserStatus": 1,
            "UserRole": 3,
            "UserPendingTask": 8
        }

    raise HTTPException(status_code=401, detail="Invalid credentials")