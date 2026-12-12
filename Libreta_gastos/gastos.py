import sqlite3
from datetime import date
from pathlib import Path


def conectar():
    p = Path(__file__).parent / "gastos.db"
    conexion2 = sqlite3.connect(p)
    conexion2.execute("""
    CREATE TABLE IF NOT EXISTS gastos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        descripcion TEXT NOT NULL,
        monto REAL NOT NULL,
        fecha TEXT NOT NULL
    )
    """)
    return conexion2
    
conectar()
"""
def agregar_gasto(descripcion: str, monto: float):
    agregar_resultado = cursor.execute(
        "INSERT INTO gastos (descripcion, monto, fecha) VALUES (?, ?, ?)",
        (descripcion, monto, date.today().isoformat())
    )
    conexion.commit()
    
    return agregar_resultado.lastrowid

def listar_gastos():
    cursor.execute("SELECT * FROM gastos")
    lista_total = cursor.fetchall()
    return lista_total

def suma_gastos():
    cursor.execute("SELECT SUM(monto) FROM gastos")
    total = cursor.fetchone()
    return total[0]
"""