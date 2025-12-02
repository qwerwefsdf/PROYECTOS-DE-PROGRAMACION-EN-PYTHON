print('********* SISTEMA DE EMPLEADOS ********')
nombre_empleado = input('nombre del  empleado: ')
edad_empleado = int(input('Edad del empleado es: '))
salario_empleado = float(input('salario del empleado: '))
es_jefe_departamento = input(' es jefe del departemaneto: responde(SI O NO)')


es_jefe_departamento = es_jefe_departamento.lower() == 'si'

# imprimir los valores del empleado
print('\n datos del empleado')
print(f'Nombre: {nombre_empleado} ')
print(f'edad del empleado: {edad_empleado}')
print(f'salario del empleado: {salario_empleado:.2f}')
print(f'es jefe del departamento: {es_jefe_departamento}')
