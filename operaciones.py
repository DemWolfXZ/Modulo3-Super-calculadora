from config import mensajes_operacion, imc_mensajes

notas = []  # se mantiene acá porque promedio la usa y la limpia

#----------OPEREACIONES BASICAS-------------
def operacion(opcion, nume1, nume2):
    if opcion == "+":
        return nume1 + nume2
    elif opcion == "-":
        return nume1 - nume2
    elif opcion == "*":
        return nume1 * nume2
    elif opcion == "/":
        if nume2 == 0:
            return None
        return nume1 / nume2
    else:
        return None

#-------------TABLA DE MULTIPLICAR NUMERO X  1 - 10---------------
def tabla():
    while True:
        nume1 = input(
            f"{mensajes_operacion[2]} (NO DEBE SER DECIMAL)\nIngrese un numero: "
        ).strip()

        try:
            nume1 = int(nume1)
            break
        except ValueError:
            print("Debe ingresar un numero entero válido.\n")
    print(f"\nTabla de multiplicar {nume1}: ")
    for num1x in range(1, 11):
        
        print(f"{nume1} x {num1x} = {nume1 * num1x}\n------------")
    print()


#-------------Promedio-------------
def promedio():
    print("\nIngrese las notas para obtener el promedio")
    while True:
        cantidad_str = input("Cuantas notas quiere ingresar?: ").strip()
        try:
            cantidad = int(cantidad_str)
            if cantidad <= 0:
                print("Debe ingresar un número mayor a 0.\n")
                continue
            break
        except ValueError:
            print("Debe ingresar un número entero válido.\n")
#LIMPIEZA DE NOTAS
    notas.clear()

    for i in range(cantidad):
        while True:
            nota_str = input(f"Ingrese la nota N° {i + 1}: ").strip()
            try:
                nota = float(nota_str)
                if nota < 1 or nota > 7:
                    print("La nota debe estar entre 1 y 7.\n")
                    continue
                notas.append(nota)
                break
            except ValueError:
                print("Debe ingresar un número válido (no letras).\n")

    notas.sort()

    for idx, nota in enumerate(notas, start=1):
        print(f"Nota N°{idx}: {nota}")

    while True:
        correcto = input("Las notas estan correctas? Si/No : ").strip().lower()
        if correcto in ("si", "no"):
            break
        print("Respuesta inválida. Escriba 'Si' o 'No'.\n")

    if correcto == "si":
        promediox = sum(notas) / len(notas)
        print(f"El promedio de sus notas es {promediox:.2f}\n")
    else:
        print("Ok, vuelve a ingresar las notas.\n")


#--------IMC--------------
def imc():
    while True:
        peso_usuario_str = input("ingrese su peso en kilogramos (kg): ").strip()
        altura_usuario_str = input("ingrese su altura (m): ").strip()

        if peso_usuario_str == "" or altura_usuario_str == "":
            print("Debe llenar los campos")
            print("Intente de nuevo")
            continue

        try:
            peso_usuario = float(peso_usuario_str)
            altura_usuario = float(altura_usuario_str)
        except ValueError:
            print("No puede ingresar letras o caracteres especiales")
            print("Intente de nuevo")
            continue

        if peso_usuario <= 0 or altura_usuario <= 0:
            print("Error!!! no puede ingresar valores negativos o cero")
            print("Intente de nuevo")
            continue

        print("Procesando sus datos... \n")
        break

    imc_valor = peso_usuario / (altura_usuario ** 2)
    print(f"Su IMC es de: {imc_valor:.2f}")
    print("Estos son los resultados de su IMC: ")

    if imc_valor < 18.5:
        print(imc_mensajes["bajo"])
    elif imc_valor < 25:
        print(imc_mensajes["normal"])
    elif imc_valor < 30:
        print(imc_mensajes["sobrepeso"])
    elif imc_valor < 35:
        print(imc_mensajes["obesidad tipo1"])
    elif imc_valor < 40:
        print(imc_mensajes["obesidad tipo2"])
    elif imc_valor < 50:
        print(imc_mensajes["obesidad tipo3"])
    else:
        print(imc_mensajes["obesidad tipo4"])
print("\n")


#------------AREA-------------------------

def area():
    while True:
        base_str = input("\nIngresa la base del triángulo en metros: ").strip()
        try:
            base = float(base_str)
            if base <= 0:
                print("La base debe ser mayor a 0.\n")
                continue
            break
        except ValueError:
            print("Debe ingresar un número válido para la base.\n")

    while True:
        altura_str = input("Ingresa la altura del triángulo en metros: ").strip()
        try:
            altura = float(altura_str)
            if altura <= 0:
                print("La altura debe ser mayor a 0.\n")
                continue
            break
        except ValueError:
            print("Debe ingresar un número válido para la altura.\n")

    area_triangulo = (base * altura) / 2
    print(f"El área del triángulo es {area_triangulo:.2f} metros cuadrados.\n")
