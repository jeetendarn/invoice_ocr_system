
import pandas as pd
from pathlib import Path

EXPORT_DIR = Path("exports")
EXPORT_DIR.mkdir(exist_ok=True)

def export_csv(data):
    df = pd.DataFrame([data])
    path = EXPORT_DIR / "invoice.csv"
    df.to_csv(path, index=False)
    return path


def export_excel(data):
    df = pd.DataFrame([data])
    path = EXPORT_DIR / "invoice.xlsx"
    df.to_excel(path, index=False)
    return path


def export_json(data):
    df = pd.DataFrame([data])
    path = EXPORT_DIR / "invoice.json"
    df.to_json(path, orient="records", indent=4)
    return path
