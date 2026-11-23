import sqlite3
from datetime import date

# conexion a BD o creacion del archivo
conexion = sqlite3.connect("gastos.db")

# Creamos la tabla
cursor = conexion.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS gastos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        descripcion TEXT NOT NULL,
        monto REAL NOT NULL,
        fecha TEXT NOT NULL
    )
""")

def agregar_gasto(descripcion: str, monto: float):
    if descripcion is None or monto is None:
        print("Aca no hay datos validos / ocurrio un error")
    else:
        cursor.execute(
            "INSERT INTO gastos (descripcion, monto, fecha) VALUES (?, ?, ?)",
            (descripcion, monto, date.today().isoformat())
        )
        conexion.commit()

def listar_gastos():
    contador = 0
    for a in cursor.execute("SELECT * FROM gastos"):
        contador += 1
        print(f"Gasto N°{contador}: {a}")

def suma_gastos():
    cursor.execute("SELECT SUM(monto) FROM gastos")
    total = cursor.fetchone()
    return total[0]