from fastapi import APIRouter
from pdf_generator import generate_certificate

router = APIRouter(prefix="/pdf", tags=["PDF Certificate"])


@router.post("/generate")
def create_certificate(student_name: str, usn: str, department: str):

    file_path = generate_certificate(student_name, usn, department)

    return {"message": "Certificate generated successfully", "file_path": file_path}
