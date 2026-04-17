def pedir_dato(mensaje):
    while True:
        opcion = input(mensaje).strip()

        if opcion == "":
            print("No puedes dejarlo vacío.")
            continue
        try:
            return int(opcion)
        except ValueError:
            print("Ingrese un número válido.")


def es_par(num):
    return num % 2 == 0

numeros = []

while True:
    print("""1. Agregar número
    2. Ver números
    3. Verificar si es par
    4. Salir""")

    opcion = pedir_dato("Ingrese una opción: ")

    if opcion == 1:
        numero = pedir_dato("\nIngrese un número: ")
        numeros.append(numero)
        print("\nNúmero guardado correctamente.\n")

    elif opcion == 2:
        if not numeros:
            print("\nNo hay números guardados aún.\n")
        else:
            print("\nLos números guardados son:\n")
            for n in numeros:
                print(n)
            print()

    elif opcion == 3:
        if not numeros:
            print("\nNo hay números para verificar.\n")
        else:
            print()
            for n in numeros:
                if es_par(n):
                    print(f"{n} es par")
                else:
                    print(f"{n} no es par")
            print()

    elif opcion == 4:
        print("\nSaliendo...")
        break

    else:
        print("\nIngrese una opción válida.\n")