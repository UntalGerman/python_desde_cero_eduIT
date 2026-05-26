sueldos = [300, 300, 300, 300, 300, 300, 500, 500, 500, 500, 700, 700]
promedio = sum(sueldos) / len(sueldos)
print(f'Sueldo promedio: ${promedio:.2f}')
if promedio < 300:
    print('Sueldo bajo')
elif 300 <= promedio <= 900:
    print('Sueldo normal')
else:
    print('Sueldo mejor de lo normal')