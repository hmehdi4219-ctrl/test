from fastapi import FastAPI
from src.models import create_tables
from src.crud import create_user, get_users


app = FastAPI()
create_tables()

@app.get("/")
def root():
    return {"message": "سلام! FastAPI من فعاله 🚀"}


@app.post("/users")
def add_user(name: str, email: str):
    create_user(name, email)
    return {"status": "user created"}


@app.get("/users")
def list_users():
    users = get_users()
    return users

