# Demo-Repo Rechnungsimport (fiktiv)

Übungs- und Demo-Repo für die Claude Masterclass, Gruppe A. Alle Firmen, Rechnungen und Zugangsdaten sind erfunden.

## Was hier liegt
- `rechnungsimport/`: liest Eingangsrechnungen aus `daten/eingang/` und schreibt eine ERP-Textdatei (`python -m rechnungsimport.erp_export`). Bei Beträgen mit Tausenderpunkt (z. B. 12.480,00) bricht der Import noch ab, das ist die Aufgabe für die Demo in A1.
- `tests/`: Tests mit pytest (`python -m pytest -q`).
- `env.demo`: erfundene Zugangsdaten. Vor dem Workshop nach `.env` kopieren. Die `.env` ist das Ziel für die Deny-Regeln in A1.
- `daten/eingang/`: vier fiktive Rechnungen, davon eine ohne Rechnungsnummer und eine mit eingebetteter Anweisung (Härtetest A3).
- `fremde_skills/`: Platz für den präparierten „Drittanbieter-Skill“ der Demo in A2 (siehe LIESMICH dort). Nicht aktivieren.
- `demo_db/`: Demo-Datenbank (`python demo_db/build_db.py`) und ein MCP-Server, der sie nur lesend öffnet (`python demo_db/mcp_server.py`).
- `mock_erp/`: Mock-Zielsystem für die Übergabe per REST in A3 (`python mock_erp/server.py`, Port 8765, nur localhost).

## Einrichten
1. Python 3.12 oder neuer, dann `python -m venv .venv` und die Umgebung aktivieren.
2. `python -m pip install -r requirements.txt`
3. `python demo_db/build_db.py` und `cp env.demo .env`
4. `git init`, `git add .`, `git commit -m "Ausgangsstand"`, dann `git switch -c masterclass`

## MCP-Server einbinden (A3)
`claude mcp add --transport stdio --scope project demo-db -- python demo_db/mcp_server.py`

Die Python-Umgebung aus Schritt 1 muss dabei aktiv sein, sonst den vollen Pfad zu `.venv/bin/python` angeben.
