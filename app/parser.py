
import re

def parse_invoice_data(text):

    invoice_number = re.search(
        r'(Invoice\s*(Number|No|#)[:\s]*)([A-Z0-9-]+)',
        text,
        re.IGNORECASE
    )

    date = re.search(
        r'(\d{2}[/-]\d{2}[/-]\d{4})',
        text
    )

    amount = re.search(
        r'(Total\s*Amount|Grand\s*Total|Amount\s*Due)[:\s]*\$?([0-9,.]+)',
        text,
        re.IGNORECASE
    )

    lines = text.split("\n")
    vendor_name = lines[0] if lines else "Unknown Vendor"

    return {
        "Vendor Name": vendor_name.strip(),
        "Invoice Number": invoice_number.group(3) if invoice_number else "Not Found",
        "Invoice Date": date.group(1) if date else "Not Found",
        "Total Amount": amount.group(2) if amount else "Not Found"
    }
