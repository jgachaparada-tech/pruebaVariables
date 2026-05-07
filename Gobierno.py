'''
el gobierno dara insentivos a los estratos 1, 2 y 3
estrato 1: 1millon 
estrato 2: 500mil
estrato 3: 200mil
estrato 4: 0
estrato 5: impuesto 350mil
estrato 6: impuesto 600mil
estrato >6 o 0 : error
el dinero solo se aplicara a deudas referidas a la educacion superior
'''
#declarar variables y pedir datos por teclado
estrato = int(input("¿cual es tu estrato?(digitar su estrato con numeros)"))
deuda = float(input("¿cual es el valor de tu deuda?(digitar en numeros decimales)"))
#condicional para validar el estrato y calcular el valor a pagar
if(estrato == 1): print("el valor a pagar es: {}".format(deuda - 1000000))
elif(estrato == 2): print("el valor a pagar es: {}".format(deuda - 500000))
elif(estrato == 3): print("el valor a pagar es: {}".format(deuda - 200000))
elif(estrato == 4): print("el valor a pagar es: {}".format(deuda))
elif(estrato == 5): print("el valor a pagar es: {}".format(deuda + 350000))
elif(estrato == 6): print("el valor a pagar es: {}".format(deuda + 600000))
else: print("error, estrato no valido")         

#declarar variables y pedir datos por teclado
# declarar variables y pedir datos por teclado
