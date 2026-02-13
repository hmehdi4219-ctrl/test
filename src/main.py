from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from src.database import engine
from src import models, crud
from src.deps import get_db

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Professional User API")

@app.get("/")
def root():
    return {"message": "API is running 🚀"}


@app.post("/users")
def create_user(name: str, email: str, db: Session = Depends(get_db)):
    return crud.create_user(db, name, email)


@app.get("/users")
def list_users(db: Session = Depends(get_db)):
    return crud.get_users(db)
@app.put("/users/{user_id}")
def update_user(user_id: int, name: str, email: str, db: Session = Depends(get_db)):
    return crud.update_user(db, user_id, name, email)


@app.delete("/users/{user_id}")
def delete_user(user_id: int, db: Session = Depends(get_db)):
    return crud.delete_user(db, user_id)
