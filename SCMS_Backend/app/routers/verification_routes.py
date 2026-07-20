from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

import models
import schemas
from database import SessionLocal

router = APIRouter(prefix="/verification", tags=["Verification"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# CREATE VERIFICATION REQUEST
@router.post("/", response_model=schemas.VerificationResponse)
def create_verification(
    verification: schemas.VerificationCreate, db: Session = Depends(get_db)
):

    new_verification = models.Verification(
        student_id=verification.student_id,
        organization_id=verification.organization_id,
        status=verification.status,
        remarks=verification.remarks,
    )

    db.add(new_verification)
    db.commit()
    db.refresh(new_verification)

    return new_verification


# GET ALL VERIFICATIONS
@router.get("/", response_model=list[schemas.VerificationResponse])
def get_verifications(db: Session = Depends(get_db)):

    return db.query(models.Verification).all()


# GET VERIFICATION BY ID
@router.get("/{id}", response_model=schemas.VerificationResponse)
def get_verification(id: int, db: Session = Depends(get_db)):

    verification = (
        db.query(models.Verification).filter(models.Verification.id == id).first()
    )

    if not verification:
        raise HTTPException(status_code=404, detail="Verification not found")

    return verification


# UPDATE VERIFICATION STATUS
@router.put("/{id}", response_model=schemas.VerificationResponse)
def update_verification(
    id: int,
    verification_data: schemas.VerificationCreate,
    db: Session = Depends(get_db),
):

    verification = (
        db.query(models.Verification).filter(models.Verification.id == id).first()
    )

    if not verification:
        raise HTTPException(status_code=404, detail="Verification not found")

    verification.status = verification_data.status
    verification.remarks = verification_data.remarks

    db.commit()
    db.refresh(verification)

    return verification


# DELETE VERIFICATION
@router.delete("/{id}")
def delete_verification(id: int, db: Session = Depends(get_db)):

    verification = (
        db.query(models.Verification).filter(models.Verification.id == id).first()
    )

    if not verification:
        raise HTTPException(status_code=404, detail="Verification not found")

    db.delete(verification)
    db.commit()

    return {"message": "Verification deleted successfully"}
