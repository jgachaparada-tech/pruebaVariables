# declarar variables y pedir datos por consola
nota1= float(input("Ingrese la primera nota: "))
nota2= float(input("Ingrese la segunda nota: "))
nota3= float(input("Ingrese la tercera nota: "))

# calcular el promedio
nota1 *= 0.3
nota2 *= 0.3
nota3 *= 0.4

promedio= nota1 + nota2 + nota3
# mostrar el resultado por consola
print("El promedio es: ", promedio)
# definir comparadores para determinar si el estudiante aprobo o no
if(promedio >= 3.0): print("usted aprobo")
else: print("usted reprobo")

