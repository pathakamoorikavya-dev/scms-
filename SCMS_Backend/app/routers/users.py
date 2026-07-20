from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

import models
import schemas

from auth import hash_password, verify_password, create_access_token
from database import SessionLocal

router = APIRouter(prefix="/users", tags=["Users"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/", response_model=list[schemas.UserResponse])
def get_users(db: Session = Depends(get_db)):
    return db.query(models.User).all()


@router.post("/register")
def register(user: schemas.UserCreate, db: Session = Depends(get_db)):

    new_user = models.User(
        name=user.name, email=user.email, password=hash_password(user.password)
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {"message": "User registered successfully", "user": new_user}


@router.post("/login")
def login(user: schemas.UserLogin, db: Session = Depends(get_db)):

    db_user = db.query(models.User).filter(models.User.email == user.email).first()

    if db_user is None:
        return {"message": "User not found"}

    if not verify_password(user.password, db_user.password):
        return {"message": "Incorrect password"}

    access_token = create_access_token(data={"sub": db_user.email})

    return {
        "message": "Login Successful",
        "access_token": access_token,
        "token_type": "bearer",
    }
