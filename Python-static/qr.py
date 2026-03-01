import qrcode
import io


def generate_qr_bytes(url, version=1, box_size=10, border=4):
    qr = qrcode.QRCode(
        version=version,
        box_size=box_size,
        border=border,
    )
    qr.add_data(url)
    qr.make(fit=True)
    img = qr.make_image(fill_color="#72b3c54e", back_color="white")
    bio = io.BytesIO()
    img.save(bio, format="PNG")
    bio.seek(0)
    return bio.getvalue()


if __name__ == '__main__':
    url = input("escriba la url que desea general: ")
    img_bytes = generate_qr_bytes(url, box_size=25, border=5)
    with open("mi_qr.png", "wb") as f:
        f.write(img_bytes)
    print("QR guardado como mi_qr.png")