# Proyecto Integrador - Etapa 3

## Descripcion
Sistema de gestion de alumnos que permite administrar una lista de estudiantes utilizando diccionarios en Python. Cada alumno tiene asociada una cantidad de cursos.

## Estructura de Datos
- **Diccionario de alumnos**: Clave = nombre del alumno, Valor = cantidad de cursos

## Funcionalidades

### 1. Añadir un alumno a la lista
Permite agregar un nuevo alumno con su nombre y cantidad de cursos asociados.

### 2. Ver la lista de alumnos
Muestra todos los alumnos registrados con sus respectivas cantidades de cursos.

### 3. Ver cantidad de cursos
Permite consultar la cantidad de cursos de un alumno especifico ingresando su nombre.

### 4. Salir
Finaliza la ejecucion del programa.

## Uso
```bash
python main.py
```

## Validaciones
- El nombre del alumno no puede estar vacio
- La cantidad de cursos debe ser un numero entero
- La cantidad de cursos no puede ser negativa
- Se verifica que el alumno exista antes de consultar sus cursos

## Optimizaciones
- Codigo modularizado en funciones
- Manejo de errores con try-except
- Validacion de datos de entrada
- Mensajes claros para el usuario