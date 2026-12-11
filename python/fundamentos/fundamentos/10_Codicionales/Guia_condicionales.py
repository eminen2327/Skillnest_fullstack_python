# 3. Calculadora de Descuentos
# Solicita el precio de un producto y la cantidad comprada. Si el total supera los $100, aplica un 15% de descuento.
#  Muestra el subtotal, el descuento aplicado y el total final.
# cantidad = int(input("Ingrese Precio de la compra:"))
# precio = 30
# subtotal = cantidad * precio
# descuento = int(subtotal * 0.15)
# total = subtotal - descuento
# if subtotal >= 100:
#     print(f"""El subtotal es {subtotal}, el descuento es de {descuento}, y el total con su respectivo descuento es de {total}.""")
# else: 
#     print(f"""El total a pagar es de: {subtotal}""")

# 2. Verificador de Edad y Acceso
# Pide al usuario su año de nacimiento. Calcula su edad y muestra si es mayor de edad (18+). Si tiene menos de 18,
# indica cuántos años le faltan para la mayoría de edad.
# año_usuario = int(input("Ingrese su año de nacimiento:"))
# año_actual = 2026
# edad = año_actual - año_usuario
# if edad < 18:
#     print(f"Tienes {edad}, eres menor de edad.")
#     print(f"Te faltan {18 - edad} años para la mayoria")
# else:
#     print(f"Tienes {edad}, eres mayor de edad")


# 9. Registro de Nombres
# Crea un arreglo vacío. Pide al usuario que ingrese 5 nombres. Guárdalos en el arreglo y, al final, imprímelos en orden inverso al que fueron ingresados.


# nombres = []

# for i in range(1, 6):
#   nombre = input(f"Ingrese el nombre {i}: ")
#   nombres.append(nombre)

# print("\nNombres en orden inverso:")
# for nombre in reversed(nombres):
#   print(nombre)