# PROGRAMA PARA CALCULAR EL PRECIO DE UN TERRENO

# SOLICITAR DATOS AL USUARIO
print('Programa para calcular el precio de un terreno:')
ancho = float(input('El ancho del terreno en metros: '))
largo = float(input('Escriba el largo del terrno en metros: '))
precio_ = float(input('Escriba el precio por metros cuadrados: '))

precioo = float(input())

# CALCULAR EL AREA Y PRECIO TOTAL
area = ancho * largo
precio_ = area * precio_
#MOSTRAR EL RESULTADO
print('Area del terrno: ', area)
print('Precio del terreno: ',precio_)