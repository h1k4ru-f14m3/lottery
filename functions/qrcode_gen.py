import qrcode, PIL, io, base64

def gen_n_decode(data):
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_M,
        border=4,
        box_size=10
    )

    qr.add_data(data)
    qr.make(fit=True)
    qr_result = qr.make_image(fill_color="black", back_color="white")

    img_io = io.BytesIO()
    qr_result.save(img_io, 'PNG')
    img_io.seek(0)

    img_mem = base64.b64encode(img_io.getvalue()).decode('utf-8')
    return img_mem