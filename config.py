#mensajes del sistema
mensajes = [
    "Bienvenido a la super calculadora",  # 0
    "Por favor ingresa una de las siguientes opciones",  # 1
    "--------------MENU PRINCIPAL--------------",  # 2
    "Nuestra super calculadora cuenta con 2 tipos de calculadora",  # 3
    "1) Calculadora normal (operaciones simples)\n"
    "2) Calculadora especial (promedio, tabla, IMC, área)\n"
    "Escribe: normal / especial / salir",  # 4
    "ERROR! ingrese una opcion valida \n"  # 5
]

mensajes_operacion = [
    "Ingresa el primer numero: ",  # 0
    "Ingresa el segundo numero: ",  # 1
    "Ingresa el numero que quieres obtener la tabla de multiplicar"  # 2
]

#mensajes de IMC
imc_mensajes = {
    "bajo": "Bajo peso: revisa tu alimentación.",
    "normal": "Peso normal: vas bien.",
    "sobrepeso": "Sobrepeso: puedes mejorar con hábitos.",
    "obesidad tipo1": "Obesidad tipo1: obesidad moderada",
    "obesidad tipo2": "Obesidad tipo2 : obesidad grave, considera apoyo profesional.",
    "obesidad tipo3": "Obesidad tipo3 : obesidad morbida, considera apoyo profesional.",
    "obesidad tipo4": "Obesidad tipo4 : doble obesidad morbida, considera apoyo profesional."    
    
}

#Datos ingreso menu
opciones_especiales = ("imc", "area", "promedio", "tabla", "volver", "salir")
tipo_menu = ("normal", "especial","salir")

signos_validos = ("+", "-", "*", "/")
