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
    
def agregar_gasto(descripcion: str, monto: float):
    con = conectar()
    agregar_resultado = con.execute(
        "INSERT INTO gastos (descripcion, monto, fecha) VALUES (?, ?, ?)",
        (descripcion, monto, date.today().isoformat())
    )
    con.commit()
    id_agregar_R = agregar_resultado.lastrowid
    con.close()
    return id_agregar_R

    
    

"""
def listar_gastos():
    cursor.execute("SELECT * FROM gastos")
    lista_total = cursor.fetchall()
    return lista_total

def suma_gastos():
    cursor.execute("SELECT SUM(monto) FROM gastos")
    total = cursor.fetchone()
    return total[0]
"""