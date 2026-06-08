
# Invoice OCR Automation System

Production-ready Invoice OCR system built using:

- FastAPI
- OpenCV
- Tesseract OCR
- Pandas
- Modern UI

## Features

- Upload Invoice PDF/Image
- OCR Text Extraction
- Extract:
  - Invoice Number
  - Vendor Name
  - Invoice Date
  - Total Amount
- Export:
  - CSV
  - Excel
  - JSON
- Beautiful responsive UI
- REST API support
- Error handling

---

# Installation

## 1. Clone Project

```bash
git clone <repo>
cd invoice_ocr_system
```

## 2. Install Dependencies

```bash
pip install -r requirements.txt
```

## 3. Install Tesseract OCR

### Windows
Download:
https://github.com/UB-Mannheim/tesseract/wiki

Add Tesseract to PATH.

### Ubuntu
```bash
sudo apt install tesseract-ocr
```

---

# Run Application

```bash
uvicorn app.main:app --reload
```

Open:
http://127.0.0.1:8000

---

# API Endpoints

## Upload Invoice

POST `/upload`

## Export CSV

GET `/export/csv`

## Export Excel

GET `/export/excel`

## Export JSON

GET `/export/json`

---

# Project Structure

```

invoice_ocr_system/
│
├── app/
│   ├── main.py
│   ├── ocr_engine.py
│   ├── parser.py
│   ├── exporter.py
│   ├── templates/
│   │   └── index.html
│   └── static/
│       └── style.css
│
├── uploads/
├── exports/
├── requirements.txt
└── README.md

```

---

# Deployment

Deploy easily on:

- Render
- Railway
- EC2
- Azure
- DigitalOcean

---

# Future Improvements

- AI invoice understanding
- Database integration
- Authentication
- Multi-user dashboard
- LLM invoice extraction

