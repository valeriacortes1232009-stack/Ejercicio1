# hola mundo

# programa para calcular el promedio de un estudiante

# variable para repetir el programa
seguir = "si"

# mientras escriba si el programa continúa
while seguir == "si":

    # pedir el nombre del estudiante
    nombre = input("Digite el nombre del estudiante: ")

    # variable para guardar la suma de las notas
    suma = 0

    # ciclo para pedir las 5 notas
    for i in range(5):

        # pedir una nota
        nota = float(input("Digite una nota: "))

        # sumar cada nota
        suma = suma + nota

    # calcular el promedio
    promedio = suma / 5

    # mostrar resultados
    print("Nombre:", nombre)
    print("Promedio:", promedio)

    # condiciones para mostrar el estado
    if promedio >= 4.5:
        print("Estado: Excelente")

    elif promedio >= 3.0:
        print("Estado: Aprobado")

    else:
        print("Estado: Reprobado")

    # preguntar si desea ingresar otro estudiante
    seguir = input("Desea ingresar otro estudiante?: ")

# final
print("Fin del programa")

# hasta pronto muchas gracias