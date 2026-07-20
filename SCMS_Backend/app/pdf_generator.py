from reportlab.pdfgen import canvas
import os


def generate_certificate(student_name, usn, department):

    folder = "certificates"

    if not os.path.exists(folder):
        os.makedirs(folder)

    file_path = os.path.join(folder, f"{usn}_certificate.pdf")

    pdf = canvas.Canvas(file_path)

    pdf.drawString(150, 750, "Student Certificate")

    pdf.drawString(100, 650, f"Student Name: {student_name}")

    pdf.drawString(100, 620, f"USN: {usn}")

    pdf.drawString(100, 590, f"Department: {department}")

    pdf.drawString(100, 520, "Certificate Verified")

    pdf.save()

    return file_path
