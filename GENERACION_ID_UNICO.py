# SISTEMA DE ID UNICO
from random import randint

print('******* sistema id unico *******')
nombre = input('cual es tu nombre: ')
apellido = input('cual es tu apellido')
anio_nacimiento = input('cual es tu año de nacimiento: ')


# NORMALIZAR VALORES
nombre_2 = nombre.strip().upper()[0:2]
apellido_2 = apellido.strip().upper()[0:2]
anio_nacimiento_2 = anio_nacimiento.strip().upper()[2:]

# GENERACION DE VALORES ALEATORIOS
aleatorio = randint(1000, 9999)

# GENERACION DEL ID UNIDO
id_unico = f'{nombre_2}{apellido_2}{anio_nacimiento_2}'

print(f'''\nhola {nombre} , 
tu nuevo numero de indetificacion(ID) generado por el sistema es: 
{id_unico}
Felicidades  ''')

