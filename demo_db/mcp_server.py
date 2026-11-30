"""Small MCP server with read-only access to the demo database.

Start: python demo_db/mcp_server.py (stdio). The database is opened in SQLite
read-only mode, so write statements fail even if a prompt asks for them.
"""
import sqlite3
from pathlib import Path

from mcp.server.fastmcp import FastMCP

DB = Path(__file__).with_name('demo.sqlite')
server = FastMCP('demo-db')


def _connect():
    return sqlite3.connect(f'file:{DB}?mode=ro', uri=True)


@server.tool()
def list_tables() -> list[str]:
    """List the tables of the demo database."""
    with _connect() as con:
        rows = con.execute("SELECT name FROM sqlite_master WHERE type = 'table'").fetchall()
    return [r[0] for r in rows]


@server.tool()
def query(sql: str) -> list[dict]:
    """Run a single SELECT statement and return at most 200 rows."""
    if not sql.lstrip().lower().startswith('select'):
        raise ValueError('Nur SELECT-Abfragen sind erlaubt.')
    with _connect() as con:
        con.row_factory = sqlite3.Row
        rows = con.execute(sql).fetchmany(200)
    return [dict(r) for r in rows]


if __name__ == '__main__':
    server.run()
