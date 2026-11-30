"""Write invoices as lines of the fictitious ERP text import (semicolon separated)."""
from pathlib import Path

from .parser import Invoice, parse_file

HEADER = 'SATZART;LIEFERANT;BELEGNR;BELEGDATUM;NETTO;UST;BRUTTO'


def to_line(invoice: Invoice) -> str:
    if invoice.missing:
        raise ValueError(f'Pflichtfelder fehlen: {", ".join(invoice.missing)}')
    return ';'.join([
        'ER',
        invoice.supplier,
        invoice.invoice_no,
        invoice.invoice_date,
        f'{invoice.net:.2f}'.replace('.', ','),
        str(invoice.vat_rate),
        f'{invoice.gross:.2f}'.replace('.', ','),
    ])


def export_folder(folder: Path, target: Path) -> list[str]:
    """Export every invoice in folder; return the files that need a human check."""
    lines = [HEADER]
    review = []
    for path in sorted(folder.glob('*.txt')):
        invoice = parse_file(path)
        try:
            lines.append(to_line(invoice))
        except ValueError:
            review.append(path.name)
    target.write_text('\n'.join(lines) + '\n', encoding='utf-8')
    return review


if __name__ == '__main__':
    base = Path(__file__).resolve().parent.parent
    out = base / 'ausgang' / 'erp_import.txt'
    out.parent.mkdir(exist_ok=True)
    to_check = export_folder(base / 'daten' / 'eingang', out)
    print(f'Exportiert nach {out}. Zur Prüfung: {to_check or "keine"}')
