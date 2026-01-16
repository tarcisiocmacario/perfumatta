import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent.parent / "perfumatta.db"

def conectar():
    conn = sqlite3.connect(DB_PATH)
    return conn

def criar_tabela_produtos():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS produtos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            codigo_barras TEXT UNIQUE,
            descricao TEXT NOT NULL,
            preco_custo REAL NOT NULL,
            preco_venda REAL NOT NULL,
            categoria TEXT,
            marca TEXT,
            quantidade INTEGER NOT NULL
        )
    """)

    conn.commit()
    conn.close()