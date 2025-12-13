# 🧮 Super Calculadora en Python

Proyecto desarrollado en **Python** como ejercicio práctico para reforzar fundamentos de programación estructurada, validaciones, uso de funciones, manejo de errores y modularización del código.

La aplicación funciona completamente por **consola** y permite al usuario interactuar mediante menús claros y controlados.

---

## 📌 Características principales

La **Super Calculadora** cuenta con dos grandes módulos:

### 🔹 Calculadora Normal

Permite realizar operaciones matemáticas básicas:

* ➕ Suma
* ➖ Resta
* ✖️ Multiplicación
* ➗ División (con validación de división por cero)

### 🔹 Calculadora Especial

Incluye funcionalidades adicionales:

* 📊 **Tabla de multiplicar** (Se entrega una tabla de multiplicar del numero indicado con valores del 1 - 10 (Solo se admiten nuemeros enteros) )
* 🧮 **Promedio de notas** (valida rango entre 1.0 y 7.0)
* ⚖️ **Cálculo de IMC** (Índice de Masa Corporal)
* 📐 **Área de un triángulo**

---

## 🗂️ Estructura del proyecto

```
📁 proyecto
│
├── main.py           # Archivo principal (menús y flujo del programa)
├── operaciones.py   # Lógica de operaciones matemáticas
└── config.py        # Mensajes, constantes y configuraciones
```

---

## ⚙️ Descripción de archivos

### `main.py`

* Controla el flujo principal del programa.
* Contiene:

  * Menú principal
  * Menú de calculadora normal
  * Menú de calculadora especial
* Llama a las funciones definidas en `operaciones.py`.

### `operaciones.py`

Contiene toda la lógica funcional del sistema:

* Operaciones básicas (+, -, *, /)
* Tabla de multiplicar
* Promedio de notas
* Cálculo de IMC
* Cálculo del área de un triángulo

Incluye:

* Validaciones de entrada
* Manejo de errores con `try/except`
* Limpieza y ordenamiento de datos

### `config.py`

Archivo de configuración que centraliza:

* Mensajes del sistema
* Mensajes de operaciones
* Rangos y textos para IMC
* Opciones válidas de menú
* Signos matemáticos permitidos

---

## ▶️ Cómo ejecutar el programa

1. Asegúrate de tener **Python 3.8 o superior** instalado.
2. Clona o descarga el proyecto.
3. Desde la carpeta del proyecto ejecuta:

```bash
python main.py
```

4. Sigue las instrucciones que aparecen en pantalla.

---

## 🛡️ Validaciones implementadas

* No permite letras en campos numéricos
* Controla división por cero
* Valida rangos de notas (1.0 a 7.0)
* Valida números positivos en IMC y área
* Evita entradas vacías
* Controla opciones inválidas en menús

---

## 🎯 Objetivo del proyecto

Este proyecto fue creado con fines **educativos**, para practicar:

* Programación modular
* Uso de funciones
* Manejo de listas
* Estructuras de control
* Validación de datos
* Buenas prácticas básicas en Python

Ideal para personas que están comenzando a programar 🚀

---

## ✍️ Autor

Proyecto desarrollado por el estudiante Alejandro Villa como parte de su proceso de aprendizaje en Python.

---

## 📌 Posibles mejoras futuras

* Agregar interfaz gráfica (Tkinter / PyQt)
* Guardar historial de operaciones
* Añadir más operaciones matemáticas
* Implementar pruebas unitarias

---

💡 *Cualquier mejora o refactorización es bienvenida como parte del aprendizaje continuo.*
