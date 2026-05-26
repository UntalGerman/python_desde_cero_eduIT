cantidad = int(input('¿Cuántos nombres desea ingresar? '))
lista_nombres = []
for i in range(cantidad):
    nombre = input(f'Ingrese el nombre {i+1}: ')
    lista_nombres.append(nombre)
print('Lista de nombres:')
print(lista_nombres)