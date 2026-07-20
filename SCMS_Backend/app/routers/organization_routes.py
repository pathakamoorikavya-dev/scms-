from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

import models
import schemas
from database import SessionLocal

router = APIRouter(prefix="/organizations", tags=["Organizations"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# CREATE ORGANIZATION
@router.post("/", response_model=schemas.OrganizationResponse)
def create_organization(
    organization: schemas.OrganizationCreate, db: Session = Depends(get_db)
):

    new_org = models.Organization(
        name=organization.name,
        email=organization.email,
        phone=organization.phone,
        address=organization.address,
        website=organization.website,
    )

    db.add(new_org)
    db.commit()
    db.refresh(new_org)

    return new_org


# GET ALL ORGANIZATIONS
@router.get("/", response_model=list[schemas.OrganizationResponse])
def get_organizations(db: Session = Depends(get_db)):

    return db.query(models.Organization).all()


# UPDATE ORGANIZATION
@router.put("/{id}", response_model=schemas.OrganizationResponse)
def update_organization(
    id: int, organization: schemas.OrganizationCreate, db: Session = Depends(get_db)
):

    org = db.query(models.Organization).filter(models.Organization.id == id).first()

    if not org:
        raise HTTPException(status_code=404, detail="Organization not found")

    org.name = organization.name
    org.email = organization.email
    org.phone = organization.phone
    org.address = organization.address
    org.website = organization.website

    db.commit()
    db.refresh(org)

    return org


# DELETE ORGANIZATION
@router.delete("/{id}")
def delete_organization(id: int, db: Session = Depends(get_db)):

    org = db.query(models.Organization).filter(models.Organization.id == id).first()

    if not org:
        raise HTTPException(status_code=404, detail="Organization not found")

    db.delete(org)
    db.commit()

    return {"message": "Organization deleted successfully"}
