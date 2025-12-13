from config import mensajes, mensajes_operacion, signos_validos,tipo_menu
from operaciones import operacion, tabla, promedio, imc, area

#MENU PRINCIPAL, ELEGIR A QUE MENU INGRESAMOS
def menu_principal():
    print(mensajes[0])
    print(mensajes[2])
    print(mensajes[3])
    print(mensajes[4])

    while True:
        tipo = input("\nSeleccione tipo de calculadora (normal/ especial) o salir: ").strip().lower()
        if tipo in tipo_menu:    
            if tipo == (tipo_menu[0]):
                menu_normal()
            elif tipo == (tipo_menu[1]):
                menu_especial()
            elif tipo == "salir":
                print("saliendo del sistema")
                print("adios")
                break
        else:
            print(mensajes[5])

#MENU OPERACIONES BASICAS
def menu_normal():
    while True:
        opcion = input(
            f"\n {mensajes[1]} \n "
            "   + => suma \n "
            "   - => resta \n "
            "   * => multiplicacion \n "
            "   / => divicion \n "
            "volver => volver al menu principal \n "
            "\n Ingrese una opcion: "
        ).strip().lower()

        if opcion in signos_validos:
            nume1 = float(input(f"\n{mensajes_operacion[0]}"))
            nume2 = float(input(mensajes_operacion[1]))

            resultado = operacion(opcion, nume1, nume2)
            #VALIDAMOS CON EL Nonne LA DIVICION QUE NO SEA / 0
            if resultado is None:
                print("Operacion invalida o division por 0\n------------")
            else:
                print("-"*30)
                print(f" La operacion de sus digos es la siguiente: {nume1} {opcion} {nume2} = {resultado}\n {"-"*30}")

        elif opcion == "volver":
            break
        else:
            print(mensajes[5])

#MENU PARA OPERACIONES ESPECIALES 
def menu_especial():
    while True:
        opcion = input(
            f"\n{mensajes[1]}\n"
            "Menu especial:\n"
            "   tabla => tabla del 1 al 10 de un numero determinado\n"
            "   promedio => promedio de notas\n"
            "   imc => indice de masa corporal\n"
            "   area => area de un triangulo\n"
            "volver => volver al menu principal\n"
            " Ingrese una opcion: "
        ).strip().lower()

        if opcion == "tabla":
            tabla()
        elif opcion == "promedio":
            promedio()
        elif opcion == "imc":
            imc()
        elif opcion == "area":
            area()
        elif opcion == "volver":
            break
        else:
            print(mensajes[5])

if __name__ == "__main__":
    menu_principal()
