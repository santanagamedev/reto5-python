# Reto 5 - Evaluación final POA
# Problema 2
# Carlos Albeto Vargas Santana
# Fundamentos de Programación
# Estudiante Ingeniería Multimedia

import os
os.system('cls')

menu = [
    ["Sencilla", "Hamburguesa", 15000],
    ["Con Queso", "Hamburguesa", 17000],
    ["Tocineta", "Hamburguesa", 22000],
    ["Doble Carne", "Hamburguesa", 25000],
    ["Con Todo", "Hamburguesa", 30000],
    ["Sencillo", "Perro", 13000],
    ["Americano", "Perro", 15000],
    ["Americano Doble", "Perro", 17000],
    ["Gaseosa", "Bebidas", 5000],
    ["Limonada", "Bebidas", 6000],
    ["Cerveza", "Bebidas", 7000],
]

# (Nombre en la lista, Título que se muestra en pantalla)
categorias = [
    ("Hamburguesa", "Hamburguesas"),
    ("Perro", "Perros Calientes"),
    ("Bebidas", "Bebidas"),
]

print("RANDY'S FOOD\n")
print("Bienvenido a Comidas RANDY'S")
print("Hoy tenemos descuento del 15% para hamburguesas con precio mayor a $20.000")
print("\nEste es nuestro menú:")

for clave, titulo in categorias:
    print(f"\n{titulo}\n")
    for nombre, categoria, precio in menu:
        if categoria == clave:
            print(f"* {nombre} ${precio:,}")

print("\n===================================")
print("===================================")

print("\nPrecio final de los productos:\n")
descuento = 0
precio_final = 0

def validador_descuento():
    for producto, categoria, precio  in menu:
        if categoria == "Hamburguesa":
            if precio > 20000:
                descuento = precio * 0.15
                precio_final = precio - descuento

                print(f"\n{categoria} {producto} Aplica decuento del 15%:")
                print(f"Precio base: ${precio:,}") 
                print(f"Descuento: ${precio:,}") 
                print(f"Precio final: ${int(precio_final):,}") 

            else:
                precio_final = precio
                print(f"\n{categoria} {producto} No aplica descuento:")
                print(f"Precio base: ${precio:,}")
                print(f"Precio final: ${precio_final:,}") 

        else:
            precio_final = precio
            print(f"\n{categoria} {producto} No aplica descuento:")
            print(f"Precio base: ${precio:,}")
            print(f"Precio final: ${precio_final:,}") 


validador_descuento()