import os
os.system("cls")
# 1.	Solicitar al usuario: 
# o	Nombre del proyecto 
# o	Cantidad de metros cuadrados a construir 
# o	Costo por metro cuadrado 
# o	Cantidad de trabajadores 
# o	Pago por trabajador 
# 2.	Definir las siguientes constantes: 
# o	IVA = 0.19 
# o	PRESUPUESTO_MAXIMO = 50000000 (50 millones) 
# 3.	Validar que todos los datos numéricos: 
# o	Sean números válidos 
# o	Sean mayores que 0
# En caso de error, manejar la situación con try-except. 
# 4.	Calcular: 
# o	Costo de materiales = metros cuadrados × costo por metro 
# o	Costo de mano de obra = trabajadores × pago por trabajador 
# o	Costo neto = suma de ambos 
# o	IVA aplicado 
# o	Costo total del proyecto 
# 5.	Usar variables auxiliares para almacenar cálculos intermedios. 
# 6.	Determinar el estado del proyecto: 
# o	Si el costo total es menor o igual al presupuesto → Dentro del presupuesto 
# o	Si supera el presupuesto hasta en un 10% → Presupuesto ajustado 
# o	Si supera en más de un 10% → Fuera de presupuesto 
# 7.	Mostrar un resumen con: 
# o	Nombre del proyecto 
# o	Costo total (redondeado a 2 decimales) 
# o	Estado del proyecto 
# ________________________________________
#  Condiciones
# •	Debe utilizar try-except para evitar errores de entrada. 
# •	Debe usar if, elif y else. 
# •	Debe definir y utilizar constantes correctamente. 
# •	El programa no debe terminar abruptamente ante errores.
IVA = 0.19
MAX_PRESU = 50000000
cant_metro = 0
costo_metro = 0
cant_traba = 0
pago_traba = 0



print("Bienvenido usuario")
proyect = input("Ingrese el nombre del proyecto:\n")
try:
    cant_metro = int(input("Ingrese la cantidad de metros cuadrados a construir:\n"))
    if cant_metro < 1:
        cant_metro = int(input("Número ingresado no válido, vuelva a ingresar la cantidad de metros cuadrados a construir:\n"))
    costo_metro = int(input("Ingrese el costo por metro cuadrado:\n"))
    if costo_metro < 1:
        costo_metro = int(input("Número ingresado no válido, vuelva a ingresar el costo por metro cuadrado.\n"))
    cant_traba = int(input("Ingrese la cantidad de trabajadores:\n"))
    if cant_traba < 1:
        cant_traba = int(input("Número ingresado no válido, vuelva a ingresar la cantidad de trabajadores:\n"))
    pago_traba = int(input("Ingrese el pago por trabajador:\n"))
    if pago_traba < 1:
        pago_traba = int(input("Número ingresado no válido, vuelva a ingresar el pago por trabajador:\n"))
    costo_mate = cant_metro * costo_metro
    costo_mano = cant_traba * pago_traba
    valor_neto = costo_mate + costo_mano
    iva = valor_neto * IVA
    presu_final = valor_neto + iva
    ajust = MAX_PRESU + (MAX_PRESU * 0.1)
    round_presu = round(presu_final,2)
    print(f"Nombre del proyecto:\n{proyect}")
    print(f"Costo final:\n{presu_final}")
    if presu_final <= MAX_PRESU:
        print("Estado del proyecto:\nDentro del presupuesto")
    elif presu_final <= ajust and presu_final >= MAX_PRESU:
        print("Estado del proyecto:\nPresupuesto ajustado")
    else:
        print("Estado del proyecto:\nFuera de presupuesto")
except:
    print("Mal hecho.")