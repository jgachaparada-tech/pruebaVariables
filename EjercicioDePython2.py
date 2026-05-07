#declarar variables y pedir datos por consola
#SOLO EL PRIMER PRODUCTO DEBE PAGAR EL 100%, SI COMPRA 2 PRODUCTOS
#COMPRA LOS 3 PRODUCTOS EL 65%
print("ingrese los precios de los tres productos")
producto1 = float(input("precio del primer producto"))
producto2 = float(input("precio del segundo producto"))
producto3 = float(input("precio del tercer producto"))

#aplicar operadores 
total = producto1 + producto2 + producto3

# Aplicar descuento según cantidad de productos
descuento = total * 0.65  # 3 productos = 35% descuento (paga 65%)
totalpagar = total - descuento

#salida de datos por consola
print(f"total a pagar es: ${total} USD, pero por llevar 3 productos su total a pagar con descuento es: ${totalpagar:.2f}")







