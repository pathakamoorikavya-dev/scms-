from fastapi import APIRouter
from utils import generate_qr

router = APIRouter(prefix="/qr", tags=["QR Code"])


@router.post("/generate")
def create_qr(data: str):

    filename = "student_qr.png"

    file_path = generate_qr(data, filename)

    return {"message": "QR Code generated successfully", "file_path": file_path}
