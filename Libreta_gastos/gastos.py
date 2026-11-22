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


while True:
    print("*****MENU*****\n1.- Agregar gasto\n2.- Mostrar todos los gastos\n3.- Total gastado\n4.- Salir del programa")
    try:
        num_ingre = int(input())
        match (num_ingre):
            case 1:
                try:
                    print("Ingresa la descripcion del gasto: ")
                    ingre_descr = input()
                    if not ingre_descr.isdigit():
                        print("Ahora ingresa el monto del gasto: ")
                        ingre_monto = int(input())
                        agregar_gasto(ingre_descr, ingre_monto)
                    else:
                        print("La descripcion debes ingresar letras, no numeros")
                except ValueError:
                    print("El dato ingresado en el monto es invalido")
                
            case 2:
                print("====== LISTA DE GASTOS ======")
                listar_gastos()
            case 3:
                print("====== TOTAL GASTADO ======")
                total_ex = suma_gastos()
                if total_ex is None:
                    print("No hay gastos que mostrar")
                else:
                    print(total_ex)
            case 4:
                conexion.close()
                print("Saliendo del programa...")
                break
            case _:
                print("Ingrese una opcion valida del 1-4")

    except ValueError:
            print("Debes ingresar un numero")