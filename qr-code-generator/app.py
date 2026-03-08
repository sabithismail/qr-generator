#!/usr/bin/env python3
"""
app.py — QR Code Generator Flask App
Features: Generate QR codes for URLs, text, WiFi, email. Download as PNG.
Packages: flask, qrcode[pil], pillow
Usage: python app.py → http://127.0.0.1:5000
"""

import os
import qrcode
import qrcode.constants
from flask import Flask, render_template, request, send_file, flash, url_for
from datetime import datetime
from io import BytesIO
import base64

app = Flask(__name__)
app.secret_key = "qr-secret-key"

# ── QR GENERATOR ──────────────────────────────────────────────────────────────
def generate_qr(data, fill_color="#000000", back_color="#ffffff", box_size=10):
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=box_size,
        border=4,
    )
    qr.add_data(data)
    qr.make(fit=True)
    img = qr.make_image(fill_color=fill_color, back_color=back_color)
    return img

def img_to_base64(img):
    buffer = BytesIO()
    img.save(buffer, format="PNG")
    buffer.seek(0)
    return base64.b64encode(buffer.getvalue()).decode()

# ── ROUTES ────────────────────────────────────────────────────────────────────
@app.route("/", methods=["GET", "POST"])
def home():
    qr_image   = None
    qr_data    = None
    qr_type    = "url"

    if request.method == "POST":
        qr_type    = request.form.get("type", "url")
        fill_color = request.form.get("fill_color", "#000000")
        back_color = request.form.get("back_color", "#ffffff")

        # build data string based on type
        if qr_type == "url":
            data = request.form.get("url", "").strip()
            if data and not data.startswith(("http://", "https://")):
                data = "https://" + data

        elif qr_type == "text":
            data = request.form.get("text", "").strip()

        elif qr_type == "wifi":
            ssid     = request.form.get("ssid", "").strip()
            password = request.form.get("password", "").strip()
            security = request.form.get("security", "WPA")
            data     = f"WIFI:T:{security};S:{ssid};P:{password};;"

        elif qr_type == "email":
            email   = request.form.get("email", "").strip()
            subject = request.form.get("subject", "").strip()
            body    = request.form.get("body", "").strip()
            data    = f"mailto:{email}?subject={subject}&body={body}"

        else:
            data = ""

        if not data:
            flash("Please fill in all required fields!", "error")
        else:
            try:
                img      = generate_qr(data, fill_color, back_color)
                qr_image = img_to_base64(img)
                qr_data  = data
                flash("QR code generated! ✔", "success")
            except Exception as e:
                flash(f"Error generating QR code: {e}", "error")

    return render_template("index.html", qr_image=qr_image,
                           qr_data=qr_data, qr_type=qr_type)

@app.route("/download", methods=["POST"])
def download():
    data       = request.form.get("data", "")
    fill_color = request.form.get("fill_color", "#000000")
    back_color = request.form.get("back_color", "#ffffff")

    if not data:
        flash("No QR data to download.", "error")
        return home()

    img    = generate_qr(data, fill_color, back_color)
    buffer = BytesIO()
    img.save(buffer, format="PNG")
    buffer.seek(0)

    filename = f"qrcode_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
    return send_file(buffer, mimetype="image/png",
                     as_attachment=True, download_name=filename)

if __name__ == "__main__":
    app.run(debug=True)