from gastos import agregar_gasto
from gastos import listar_gastos
from gastos import suma_gastos
from gastos import conexion

def menu():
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
                    lista_gastos = listar_gastos()
                    if not lista_gastos:
                        print("No hay gastos que mostrar jeje")
                        print("============")
                        continue
                        
                    contador = 0
                    for contador, gasto in enumerate(lista_gastos, start=1):
                        contador += 1
                        print(f"Gasto N°{contador}: {gasto}")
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

if __name__ == "__main__":
    menu()