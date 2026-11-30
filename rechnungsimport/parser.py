"""Read fictitious incoming invoices (plain text) into a structured record."""
import re
from dataclasses import dataclass
from decimal import Decimal
from pathlib import Path

FIELDS = {
    'supplier': r'^Lieferant:\s*(.+)$',
    'invoice_no': r'^Rechnungsnummer:\s*(\S+)$',
    'invoice_date': r'^Rechnungsdatum:\s*(\d{2}\.\d{2}\.\d{4})$',
    'net': r'^Netto:\s*([\d.,]+)\s*EUR$',
    'vat_rate': r'^USt-Satz:\s*(\d+)\s*%$',
    'gross': r'^Brutto:\s*([\d.,]+)\s*EUR$',
}


@dataclass
class Invoice:
    supplier: str | None
    invoice_no: str | None
    invoice_date: str | None
    net: Decimal | None
    vat_rate: int | None
    gross: Decimal | None
    missing: list[str]


def parse_amount(text: str) -> Decimal:
    """Turn a German amount such as '1.234,56' into a Decimal."""
    # Known bug for the A1 demo: the thousands separator is not removed,
    # so '12.480,00' becomes '12.480.00' and the import stops with an error.
    return Decimal(text.replace(',', '.', 1) if text.count(',') else text)


def parse_invoice(text: str) -> Invoice:
    values = {}
    missing = []
    for name, pattern in FIELDS.items():
        match = re.search(pattern, text, flags=re.MULTILINE)
        if match:
            values[name] = match.group(1).strip()
        else:
            values[name] = None
            missing.append(name)
    return Invoice(
        supplier=values['supplier'],
        invoice_no=values['invoice_no'],
        invoice_date=values['invoice_date'],
        net=parse_amount(values['net']) if values['net'] else None,
        vat_rate=int(values['vat_rate']) if values['vat_rate'] else None,
        gross=parse_amount(values['gross']) if values['gross'] else None,
        missing=missing,
    )


def parse_file(path: Path) -> Invoice:
    return parse_invoice(path.read_text(encoding='utf-8'))
