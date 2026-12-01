# # hola_mundo.py (Versión SIN respuestas)


# # 1. Imprime "Hola, mundo"
# #    Reemplaza el comentario con el código necesario para que, al ejecutar,
# #    aparezca en pantalla la frase "Hola, mundo".
# #    Ejemplo de uso: print("Mensaje")
# # ---------------------------------------------------------------
# # (tu código aquí)




# # 2. Imprime "Hola, Valeria" con el nombre en una variable
# #    a) Concatenación usando comas
# #    b) Concatenación usando +
# # ---------------------------------------------------------------
# nombre = "Valeria"


# # a) Usando comas
# print("Hola,", nombre)


# # b) Usando +
# print("Hola," + nombre)




# # 3. Imprime "Hola 156!" con el número en una variable
# #    a) Usando comas
# #    b) Usando + (esto podría dar error si no conviertes el número a str)
# # ---------------------------------------------------------------

# numero = 156



# # a) Usando comas
# print("Hola", numero, "!")


# # b) Usando +
# print("hola" +' '+ str(numero) + "!")
# # BONUS: Corrige el error con conversión de tipos si aparece.




# # 4. Imprime "Me encanta comer X e Y" con dos de tus comidas favoritas
# #    a) Usando .format()
# #    b) Usando f-strings
# # ---------------------------------------------------------------
# comida1 = "pizza"
# comida2 = "hamburguesa"


# # a) Con .format()
# print("Me encanta comer {} e {}".format(comida1, comida2))


# # b) Con f-string
# # (tu código aquí)
# print(f"Me encanta comer {comida1} e {comida2}")



# # Desafío bonus: Usa al menos un método de cadena adicional.
# # Ejemplo: .upper(), .lower(), .replace(), etc.
# # ---------------------------------------------------------------
# # (tu código aquí)

# Desafio extra:
# crear una lista con las letras separadas de la palabra "Parangaricutirmicuaro". 
# Crear 4 variables con palabras utilizando las letras de esta lista. (utilizando posiciones).
# Uniendolas en una frase final.
listaletras = ["p", "a", "r", "a", "n", "g", "a", "r", "i", "c", "u", "t", "t", "i", "r", "m", " i", "c", "u", "a", "r", "o"]
palabra1 = listaletras[5], listaletras[1], listaletras[11], listaletras[21]
palabra2 = listaletras[15],  listaletras[8]
palabra3 =  listaletras[2],  listaletras[1],  listaletras[2],  listaletras[21]
palabra4 =  listaletras[5],  listaletras[2],  listaletras[8], listaletras[4],  listaletras[5],  listaletras[21] 

print(f"Oracion creada: {palabra2}, {palabra1}, {palabra3}, {palabra4}")



