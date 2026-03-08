# 📱 QR Code Generator

A Flask web app to generate QR codes for URLs, text, WiFi credentials, and email — with custom colors and instant PNG download!

---

## ✨ Features

| Feature | Detail |
|---|---|
| **URL QR** | Generate QR for any website link |
| **Text QR** | Encode any plain text |
| **WiFi QR** | Scan to connect to WiFi instantly |
| **Email QR** | Pre-filled email with subject and body |
| **Custom colors** | Pick QR and background colors |
| **Download PNG** | Save QR code as image file |

---

## 📦 Installation

```bash
pip install -r requirements.txt
```

## 🚀 How to Run

```bash
python app.py
```
Open: **http://127.0.0.1:5000**

---

## 📁 Project Structure

```
qr-code-generator/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── templates/
│   ├── base.html
│   └── index.html
└── static/
    └── css/style.css
```

---

## 🌱 Ideas to Extend

- [ ] Batch QR generation from CSV
- [ ] QR code scanner using webcam
- [ ] Save history of generated QR codes
- [ ] Deploy to Render.com

---

## 📄 License
MIT — free to use, modify, and share.
