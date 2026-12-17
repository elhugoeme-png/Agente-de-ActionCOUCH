"""Base local (SQLite) con el avance de cada contacto. Está en .gitignore (*.db)."""
import sqlite3
from datetime import datetime, timezone

from .config import RAIZ, obtener


def conectar(ruta=None):
    con = sqlite3.connect(ruta or obtener("DB_RUTA", str(RAIZ / "agente.db")))
    con.executescript("""
        CREATE TABLE IF NOT EXISTS secuencia (
            contact_id TEXT PRIMARY KEY,
            inicio TEXT NOT NULL,
            paso INTEGER NOT NULL DEFAULT 0,
            ultimo_envio TEXT
        );
        CREATE TABLE IF NOT EXISTS recordatorios (
            event_id TEXT PRIMARY KEY,
            enviado TEXT NOT NULL
        );
    """)
    return con


def ahora_iso():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")
