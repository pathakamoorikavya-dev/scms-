from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import SessionLocal
from models import Student
from schemas import StudentCreate, StudentResponse

router = APIRouter(prefix="/students", tags=["Students"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# CREATE STUDENT
@router.post("/", response_model=StudentResponse)
def create_student(student: StudentCreate, db: Session = Depends(get_db)):

    existing_student = db.query(Student).filter(Student.email == student.email).first()

    if existing_student:
        raise HTTPException(status_code=400, detail="Student already exists")

    new_student = Student(
        full_name=student.full_name,
        usn=student.usn,
        email=student.email,
        department=student.department,
        year=student.year,
    )

    db.add(new_student)
    db.commit()
    db.refresh(new_student)

    return new_student


# GET ALL STUDENTS
@router.get("/", response_model=list[StudentResponse])
def get_students(db: Session = Depends(get_db)):

    return db.query(Student).all()


# GET STUDENT BY ID
@router.get("/{id}", response_model=StudentResponse)
def get_student(id: int, db: Session = Depends(get_db)):

    student = db.query(Student).filter(Student.id == id).first()

    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    return student


# UPDATE STUDENT
@router.put("/{id}", response_model=StudentResponse)
def update_student(id: int, student_data: StudentCreate, db: Session = Depends(get_db)):

    student = db.query(Student).filter(Student.id == id).first()

    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    student.full_name = student_data.full_name
    student.usn = student_data.usn
    student.email = student_data.email
    student.department = student_data.department
    student.year = student_data.year

    db.commit()
    db.refresh(student)

    return student


# DELETE STUDENT
@router.delete("/{id}")
def delete_student(id: int, db: Session = Depends(get_db)):

    student = db.query(Student).filter(Student.id == id).first()

    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    db.delete(student)
    db.commit()

    return {"message": "Student deleted successfully"}
