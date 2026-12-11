# # Mensaje inicial
# nombre = "Alex"
# print("Hola", nombre)


# for n in range(1, 4):
#     print(n)

# print(int(7.9), float(3), type("5")) 
# nombre = "PequeñaSon"
# edad = 16
# print(f"Hola {nombre} {edad}"); print("Hola {} {}".format(nombre, edad)); print("Hola %s %d" % (nombre, edad))

# texto = "PYTHON web"
# print(texto.lower().replace("web", "3").upper())

# palabra = "banana"
# print(palabra.count("a"), palabra.find("na"), palabra[0])

# print("A12".isalnum(), "ABC".isalpha(), "123".isdigit(), "ABC".islower(), "ABC".isupper())

# datos = [4, 8, 12]
# datos[1] = 10
# datos.append(20)
# datos.pop(0)

# a = [1, 2] * 2 + [3]
# print(a[1:4])

# p = {"nombre": "Sol", "edad": 16}
# print("edad" in p, p.get("curso", "Sin curso"), len(p))

# a = {"x": 1}
# b = a.copy()
# b.update({"x": 2})
# a.clear()
# print(len(a), b["x"])

# a = float(input("Primera nota: "))
# b = float(input("Segunda nota: "))
# promedio = (a + b) / 2
# if promedio >= 6:
#     print("Sobresaliente")
# elif promedio >= 4:
#     print(f"Aprobado: {promedio}")
# else:
#     print("Reprobado")

# archivo = "Informe FINAL.PY".lower()
# partes = archivo.split(" ")
# nombre = "_".join(partes)
# if nombre.endswith(".py"):
#     print(nombre)
# else:
#     print("Inválido")

# nombres = ["Ana", "Luis", "Eva"]
# nombres.reverse()
# if nombres.index("Ana") == 2:
#     print(nombres[0])
# else:
#     print("Ana")

# t = (9, 3, 6)
# a = [9, 3, 6]
# b = sorted(a)
# a.sort(reverse=True)
# if sum(t) == 18 and max(t) - min(t) == 6:
#     print(b[0], a[0], t[:2])
# else:
#     print("Error")


# codigo = "AB12"
# if len(codigo) == 4 and codigo.isalnum() and not codigo.isalpha():
#     print("Válido")
# elif codigo.isdigit() or codigo.islower():
#     print("Revisar")
# else:
#     print("Inválido")

# usuarios = {"u1": {"edad": 18, "cursos": ["Python", "Web"]}}
# u = usuarios["u1"]
# if u["edad"] >= 18 and "Python" in u["cursos"]:
#     print(u["cursos"][1])
# else:
#     print("Sin acceso")

# stock = {"a": 2, "b": 4, "c": 1}
# x = stock.pop("b")
# del stock["c"]
# if "b" not in stock and x == 4:
#     print(len(stock))
# else:
#     print(0)

# n = 25
# if n > 10:
#     print("A")
# if n > 20:
#     print("B")
# elif n > 5:
#     print("C")
# else:
#     print("D")

# codigo = "PY2026"
# if codigo == "PY2026":
#     print("Correcto")
# else:
#     print("Incorrecto")

# niveles = ("básico", "medio")
# niveles1 = "avanzado"
# if niveles1 == "avanzado":
#     print(niveles)

# cantidad = 3
# if cantidad > 0:
#     print("Productos: ", cantidad)
# else:
#     print("Sin productos")

# archivo = input("Archivo: ").lower()
# if archivo.endswith(".py") and len(archivo) > 3:
#     print("Archivo Python")
# else:
#     print("Archivo inválido")

# nombre = input("Ingrese su nombre:")
# nota1 = float(input("Ingrese su primera nota:"))
# nota2 = float(input("Ingrese su segunda nota:"))
# nota3 = float(input("Ingrese su tercera nota:"))
# Lista_nota = [nota1, nota2, nota3]
# if Lista_nota >= 4.0:
#     print()

# nombre = input("Ingrese el nombre del estudiante: ")

# notas = []
# for i in range(1, 4):
#   nota = float(input(f"Ingrese la nota {i}: "))
#   notas.append(nota)

# # Validar que todas las notas estén en el rango [1.0, 7.0]
# if any(n < 1.0 or n > 7.0 for n in notas):
#   print("Datos no válidos: todas las notas deben estar entre 1.0 y 7.0.")
# else:
#   promedio = sum(notas) / len(notas)
#   nota_mayor = max(notas)
#   nota_menor = min(notas)

#   # Clasificar sin redondear el promedio previamente
#   if promedio >= 6.0:
#     clasificacion = "Sobresaliente"
#   elif promedio >= 4.0:
#     clasificacion = "Aprobado"
#   else:
#     clasificacion = "Reprobado"

#   print(f"Estudiante: {nombre}")
#   print(f"Promedio: {promedio:.2f}")
#   print(f"Nota mayor: {nota_mayor}")
#   print(f"Nota menor: {nota_menor}")
#   print(f"Clasificación: {clasificacion}")

categorias_permitidas = ("estudiante", "expositor")

asistente = {
    "nombre": input("Ingrese nombre ficticio: "),
    "edad": int(input("Ingrese edad entera: ")),
    "categoria": input("Ingrese categoría: ").lower(),
    "inscripcion": input("¿Tiene inscripción? (si/no): ").lower(),
    "codigo": input("Ingrese código: "),
}

edad = asistente["edad"]
categoria = asistente["categoria"]
inscripcion = asistente["inscripcion"]
codigo = asistente["codigo"]

# Validación en estricto orden de prioridad: edad -> categoría -> inscripción -> código
# if not (15 <= edad <= 99):
#   print("Acceso denegado: la edad debe estar entre 15 y 99 años.")
# elif categoria not in categorias_permitidas:
#   print("Acceso denegado: categoría no permitida.")
# elif inscripcion != "si":
#   print("Acceso denegado: se requiere inscripción válida ('si').")
# elif not (len(codigo) == 6 and codigo.isalnum() and codigo[:2] == "LV"):
#   print("Acceso denegado: código inválido.")
# else:
#   print(f"Acceso autorizado: {asistente['nombre']}")

# if not (15 <= edad <= 99):
#   print("Acceso denegado: la edad debe estar entre 15 y 99 años.")
# elif categoria not in categorias_permitidas:
#   print("Acceso denegado: categoría no permitida.")
# elif inscripcion != "si":
#   print("Acceso denegado: se requiere inscripción válida ('si').")
# elif not (len(codigo) == 6 and codigo.isalnum() and codigo[:2] == "LV"):
#   print("Acceso denegado: código inválido.")
# else:
#   print(f"Acceso autorizado: {asistente['nombre']}")