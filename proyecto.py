def ingresar_calificaciones():
    materias = []
    notas = []

    while True:
        nombre = input("Ingresa el nombre de la materia: ")

        while True:
            try:
                nota = float(input("Ingresa la nota (0 a 10): "))
                if 0 <= nota <= 10:
                    break
                else:
                    print("La nota debe estar entre 0 y 10.")
            except ValueError:
                print("Debes ingresar un número válido.")

        materias.append(nombre)
        notas.append(nota)

        continuar = input("¿Quieres agregar otra materia? (s/n): ").lower()
        if continuar != 's':
            break

    return materias, notas

def calcular_promedio(notas):
    if len(notas) == 0:
      return 0
    return sum(notas) / len(notas)


def determinar_estado(notas, umbral=5.1):
    aprobado = []
    reprobado = []
    for i in range(len(notas)):
        if notas [i] >= umbral:
            aprobado.append(i)
        else:
            reprobado.append(i)

    return aprobado, reprobado

def encontrar_extremos(calificaciones):
    if len(calificaciones) == 0:
        return [], []

    max_val = max(calificaciones)
    min_val = min(calificaciones)

    max_indices = []
    min_indices = []

    for i in range(len(calificaciones)):
        if calificaciones[i] == max_val:
            max_indices.append(i)
        if calificaciones[i] == min_val:
            min_indices.append(i)

    return max_indices, min_indices

def main():
    materias, notas = ingresar_calificaciones()

    if len(materias) == 0:
        print("No ingresaste ninguna materia.")
        return

    promedio = calcular_promedio(notas)
    aprobadas, reprobadas = determinar_estado(notas)
    max_i, min_i = encontrar_extremos(notas)

    print("\n--- RESUMEN ---")

    print("\nMaterias y calificaciones:")
    for i in range(len(materias)):
        print(f"{materias[i]}: {notas[i]}")

    print(f"\nPromedio general: {promedio:.2f}")

    print("\nMaterias aprobadas:")
    for i in aprobadas:
        print(f"{materias[i]}: {notas[i]}")

    print("\nMaterias reprobadas:")
    for i in reprobadas:
        print(f"{materias[i]}: {notas[i]}")

    print("\nMejores materias:")
    for i in max_i:
        print(f"{materias[i]} con {notas[i]}")

    print("\nPeores materias:")
    for i in min_i:
        print(f"{materias[i]} con {notas[i]}")
       
    print("\nGracias por usar el programa 👋")
    
    
# materias, notas = ingresar_calificaciones()

# print("\n--- RESULTADOS ---")

# for i in range(len(materias)):
#     print(materias[i], notas[i])

# promedio = calcular_promedio(notas)
# print("Promedio:", promedio)

# aprobado, reprobado = determinar_estado(notas)
# print("Aprobadas:", [materias[i] for i in aprobado])
# print("Reprobadas:", [materias[i] for i in reprobado])


# max_index, min_index = encontrar_extremos(notas)
# print("Materia con mayor nota:", materias[max_index], "con nota", notas[max_index]) 
# print("Materia con menor nota:", materias[min_index], "con nota", notas[min_index]) 

if __name__ == "__main__":
    main()