anio = int(input('Ingrese un año: '))
if anio % 400 == 0:
    print('ES BISIESTO')
elif anio % 4 == 0 and anio % 100 != 0:
    print('ES BISIESTO')
else:
    print('NO ES BISIESTO')