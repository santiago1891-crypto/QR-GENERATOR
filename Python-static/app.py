from flask import Flask, render_template, request
import base64
from qr import generate_qr_bytes

app = Flask(__name__)



#metodo para general qr con informacion de formulario html 
@app.route('/', methods=['GET', 'POST'])
def index():
    img_data = None
    url = ''
    if request.method == 'POST':
        url = request.form.get('url', '').strip()
        if url:
            png = generate_qr_bytes(url)
            b64 = base64.b64encode(png).decode('ascii')
            img_data = f"data:image/png;base64,{b64}"
    return render_template('index.html', img_data=img_data, url=url)


if __name__ == '__main__':
    app.run(debug=True)
