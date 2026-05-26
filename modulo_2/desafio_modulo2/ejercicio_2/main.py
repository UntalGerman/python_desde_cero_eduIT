rol = input('Ingrese su rol (admin o profesor): ')
if rol == 'admin' or rol == 'profesor':
    contrasena = input('Ingrese su contraseña: ')
    if contrasena == '1234':
        nombre = input('Ingrese su nombre: ')
        if nombre != '':
            print(f'Bienvenido/a {nombre}')
        else:
            print('El nombre no puede estar vacío')
    else:
        print('Contraseña incorrecta')
else:
    print('Rol no válido')