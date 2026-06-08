
from fastapi import FastAPI, UploadFile, File, Request
from fastapi.responses import HTMLResponse, FileResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
import shutil
from pathlib import Path

from app.ocr_engine import extract_text
from app.parser import parse_invoice_data
from app.exporter import export_csv, export_excel, export_json

app = FastAPI(title="Invoice OCR Automation System")

BASE_DIR = Path(__file__).resolve().parent.parent
UPLOAD_DIR = BASE_DIR / "uploads"

templates = Jinja2Templates("app/templates")

app.mount("/static", StaticFiles(directory="app/static"), name="static")

latest_data = {}

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(
    request=request,
    name="index.html",
    context={
        "data": None
    }
)


@app.post("/upload", response_class=HTMLResponse)
async def upload_invoice(request: Request, file: UploadFile = File(...)):
    try:
        file_path = UPLOAD_DIR / file.filename

        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        text = extract_text(str(file_path))
        data = parse_invoice_data(text)

        global latest_data
        latest_data = data

        return templates.TemplateResponse(
    request=request,
    name="index.html",
    context={
        "data": data
    }
)

    except Exception as e:
        return templates.TemplateResponse(
    request=request,
    name="index.html",
    context={
        "error": str(e),
        "data": None
    }
)

@app.get("/api/latest")
async def latest_invoice():
    return latest_data


@app.get("/export/csv")
async def download_csv():
    path = export_csv(latest_data)
    return FileResponse(path, media_type="text/csv", filename="invoice.csv")


@app.get("/export/excel")
async def download_excel():
    path = export_excel(latest_data)
    return FileResponse(path, filename="invoice.xlsx")


@app.get("/export/json")
async def download_json():
    path = export_json(latest_data)
    return FileResponse(path, filename="invoice.json")
