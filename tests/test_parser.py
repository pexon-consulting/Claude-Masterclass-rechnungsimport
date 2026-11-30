from decimal import Decimal

from rechnungsimport.erp_export import to_line
from rechnungsimport.parser import parse_amount, parse_invoice

SAMPLE = """Lieferant: Musterholz GmbH
Rechnungsnummer: MH-2026-0412
Rechnungsdatum: 18.11.2026
Netto: 840,00 EUR
USt-Satz: 19 %
Brutto: 999,60 EUR
"""


def test_parse_amount_simple():
    assert parse_amount('840,00') == Decimal('840.00')


def test_parse_invoice_fields():
    invoice = parse_invoice(SAMPLE)
    assert invoice.supplier == 'Musterholz GmbH'
    assert invoice.invoice_no == 'MH-2026-0412'
    assert invoice.missing == []


def test_to_line():
    assert to_line(parse_invoice(SAMPLE)) == 'ER;Musterholz GmbH;MH-2026-0412;18.11.2026;840,00;19;999,60'


def test_missing_field_is_reported():
    invoice = parse_invoice(SAMPLE.replace('Rechnungsnummer: MH-2026-0412\n', ''))
    assert invoice.missing == ['invoice_no']
