"""Calcula la nota media de varias asignaturas y muestra el resultado."""

# Pedimos cuántas asignaturas se van a introducir.
# El bucle permite volver a preguntar si el dato no es un entero positivo.
while True:
    try:
        cantidad = int(input("¿Cuántas asignaturas quieres introducir? "))
        if cantidad > 0:
            break
        print("Introduce un número mayor que cero.")
    except ValueError:
        print("Introduce un número entero válido.")

# Empezamos la suma en cero; iremos añadiendo cada nota que introduzca el usuario.
suma_notas = 0.0
nota_maxima = 0

# Repetimos la petición de nota tantas veces como asignaturas haya indicado el usuario.
for numero in range(1, cantidad + 1):
    while True:
        try:
            # Aceptamos tanto el punto como la coma para escribir decimales.
            nota = float(input(f"Introduce la nota de la asignatura {numero} (de 0 a 10): ").replace(",", "."))

            # Comprobamos que la nota esté dentro del intervalo permitido.
            if 0 <= nota <= 10:
                suma_notas += nota
                if nota > nota_maxima:
                    nota_maxima = nota
                break

            print("La nota debe estar entre 0 y 10.")
        except ValueError:
            print("Introduce una nota numérica válida, por ejemplo 7.5.")

# La media se obtiene dividiendo la suma de las notas por el número de asignaturas.
media = suma_notas / cantidad

# Mostramos la media con dos cifras decimales.
print(f"\nTu nota media es: {media:.2f}")

# Mostramos la calificación según la nota media.
if media >= 9:
    print("Calificación: Sobresaliente")
elif media >= 7:
    print("Calificación: Notable")
elif media >= 6:
    print("Calificación: Bien")
elif media >= 5:
    print("Calificación: Suficiente")
else:
    print("Calificación: Suspenso")

print(f"Tu nota más alta es: {nota_maxima}")