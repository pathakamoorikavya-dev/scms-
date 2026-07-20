import qrcode
import os


def generate_qr(data: str, filename: str):

    folder = "qr_codes"

    if not os.path.exists(folder):
        os.makedirs(folder)

    file_path = os.path.join(folder, filename)

    qr = qrcode.QRCode(version=1, box_size=10, border=5)

    qr.add_data(data)
    qr.make(fit=True)

    img = qr.make_image()

    img.save(file_path)

    return file_path
