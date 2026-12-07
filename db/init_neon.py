"""Cria as tabelas e índices do projeto em um banco PostgreSQL (ex.: Neon).

Uso:
    export DATABASE_URL='postgresql://...'   # connection string do Neon
    python db/init_neon.py
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

import psycopg

BASE = Path(__file__).parent


def main() -> None:
    url = os.environ.get("DATABASE_URL")
    if not url:
        sys.exit("Defina a variável de ambiente DATABASE_URL.")

    with psycopg.connect(url) as connection:
        for name in ("schema.sql", "indexes.sql"):
            print(f"Executando {name}...")
            connection.execute((BASE / name).read_text(encoding="utf-8"))
        tables = connection.execute(
            "SELECT table_name FROM information_schema.tables "
            "WHERE table_schema = 'public' ORDER BY table_name"
        ).fetchall()
    print("Tabelas criadas:", ", ".join(t[0] for t in tables))


if __name__ == "__main__":
    main()
