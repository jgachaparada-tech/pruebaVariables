#declarar variables y pedir datos por teclado
num1 = int(input("ingresa el valor de cualquier numero 1 "))
num2 = int(input("ingresa el valor de cualquier numero 2 "))

#implementar operadores( aritmeticos )= aprender de asignacion
suma = num1 + num2
resta = num1 - num2 
mult = num1 * num2
div = num1 / num2 
div2 = num1 // num2 
mod = num1 % num2
pot = num1 ** num2

#salida de datos por consola
print(f"SUMA: {suma}")
print(f"RESTAR: {resta}")
print(f"MULTIPLICACION: {mult}")
print(f"DIVISION: {div}")
print(f"DIVISION ENTERA: {div2}")
print(f"MODULO: {mod}")
print("Cantidad de dígitos:", len(str(pot)))






