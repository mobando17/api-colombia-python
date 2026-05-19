from informacion_colombia import mostrar_informacion
from departamentos_capitales import mostrar_departamentos
from regiones_colombia import mostrar_regiones
from atracciones_turisticas import mostrar_atracciones


while True:

    print("\nMenú Interactivo")
    print("1. Información general de Colombia")
    print("2. Departamentos y capitales")
    print("3. Regiones de Colombia")
    print("4. Atracciones turísticas")
    print("5. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        mostrar_informacion()

    elif opcion == "2":
        mostrar_departamentos()

    elif opcion == "3":
        mostrar_regiones()

    elif opcion == "4":
        mostrar_atracciones()

    elif opcion == "5":
        print("Finalizamos el programa.")
        break

    else:
        print("Opción no válida.")

