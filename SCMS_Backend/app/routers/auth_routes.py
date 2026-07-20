from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

import models
import schemas

from database import SessionLocal
from auth import verify_password, create_access_token

router = APIRouter(prefix="/admin", tags=["Admin Authentication"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/login")
def admin_login(admin: schemas.AdminLogin, db: Session = Depends(get_db)):

    db_admin = db.query(models.Admin).filter(models.Admin.email == admin.email).first()

    if db_admin is None:
        return {"message": "Admin not found"}

    if not verify_password(admin.password, db_admin.password):
        return {"message": "Incorrect password"}

    token = create_access_token(data={"sub": db_admin.email, "role": "admin"})

    return {
        "message": "Admin login successful",
        "access_token": token,
        "token_type": "bearer",
    }
