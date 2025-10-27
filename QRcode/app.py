from flask import Flask, render_template, request, send_file
import qrcode
from io import BytesIO

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    qr_img = None
    if request.method == "POST":
        data = request.form.get("link")
        if data:
            # Generate QR code in memory
            img = qrcode.make(data)
            buffer = BytesIO()
            img.save(buffer, format="PNG")
            buffer.seek(0)
            return send_file(buffer, mimetype="image/png", as_attachment=True, download_name="qrcode.png")
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)
