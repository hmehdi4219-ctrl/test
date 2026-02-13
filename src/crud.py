from . import models
from sqlalchemy.orm import Session


def update_user(db: Session, user_id: int, name: str, email: str):
    user = db.query(models.User).filter(models.User.id == user_id).first()
    
    if not user:
        return None

    user.name = name
    user.email = email

    db.commit()
    db.refresh(user)

    return user


def delete_user(db: Session, user_id: int):
    user = db.query(models.User).filter(models.User.id == user_id).first()

    if not user:
        return None

    db.delete(user)
    db.commit()

    return user
