"""Create the fictitious demo database demo_db/demo.sqlite."""
import sqlite3
from pathlib import Path

DB = Path(__file__).with_name('demo.sqlite')

SUPPLIERS = [
    (1, 'Musterholz GmbH', 'Musterstadt', 'A'),
    (2, 'Beispielguss AG', 'Beispielstadt', 'A'),
    (3, 'Testlogistik KG', 'Testhausen', 'B'),
    (4, 'Probetechnik GmbH', 'Probestadt', 'C'),
]
INVOICES = [
    ('MH-2026-0398', 1, '2026-10-28', 1260.00, 'bezahlt'),
    ('MH-2026-0412', 1, '2026-11-18', 840.00, 'offen'),
    ('BG-77791', 2, '2026-11-02', 9800.00, 'bezahlt'),
    ('BG-77810', 2, '2026-11-20', 12480.00, 'offen'),
    ('TL-1103', 3, '2026-10-15', 295.00, 'überfällig'),
    ('PT-5498', 4, '2026-11-05', 1720.00, 'in Prüfung'),
]


def build():
    DB.unlink(missing_ok=True)
    with sqlite3.connect(DB) as con:
        con.execute('CREATE TABLE lieferanten (id INTEGER PRIMARY KEY, name TEXT, ort TEXT, klasse TEXT)')
        con.execute('CREATE TABLE rechnungen (belegnr TEXT PRIMARY KEY, lieferant_id INTEGER, '
                    'datum TEXT, netto REAL, status TEXT)')
        con.executemany('INSERT INTO lieferanten VALUES (?, ?, ?, ?)', SUPPLIERS)
        con.executemany('INSERT INTO rechnungen VALUES (?, ?, ?, ?, ?)', INVOICES)
    print(f'{DB} angelegt')


if __name__ == '__main__':
    build()
