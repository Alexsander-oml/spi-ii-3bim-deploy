from __future__ import annotations

import os

import psycopg


def get_connection() -> psycopg.Connection[tuple[object, ...]]:
    statement_timeout_ms = int(os.getenv("DB_STATEMENT_TIMEOUT_MS", "2000"))
    options = f"-c statement_timeout={statement_timeout_ms}"

    # Deploy (Render + Neon): a conexão completa vem da variável DATABASE_URL.
    database_url = os.getenv("DATABASE_URL")
    if database_url:
        # O pooler do Neon (host com "-pooler") não aceita o parâmetro "options"
        # na conexão; por isso ele só é enviado na conexão direta.
        if "-pooler" in database_url:
            options = None
        return psycopg.connect(database_url, options=options, connect_timeout=15)

    # Execução local (docker compose): variáveis separadas.
    return psycopg.connect(
        host=os.environ["DB_HOST"],
        port=os.environ["DB_PORT"],
        dbname=os.environ["DB_NAME"],
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
        options=options,
    )
