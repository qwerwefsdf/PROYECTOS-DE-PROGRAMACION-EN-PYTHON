#CONVERSION DE TIPOS DE DATOS

#convertir de cadena a numeros
numero_cadena = '10'
numero_entero = int(numero_cadena)
print(f'valor numerico en cadena: {numero_cadena}')
print(f'cadena a entero: {numero_entero}')

#CONVERTIR DE CADENA A FLOTANTE
numero_cadena = '3.14'
numero_flotante = float(numero_cadena)
print(f'conversion de cadena a flotante: {numero_flotante}')

# CONVERTIR DE NUMERO A CADENA
numero_entero = 25
numero_cadena = str(numero_entero)
print(f'convertir de numero a cadena: {numero_cadena}')

# CONVERTIR A BOLEANO
# TIPO BOOL ES FALSO EN LOS SIGUIENTES CASOS
# SI EL VALOR ES 0, CADENA VACIA, O NONE , ENTONCES REGRESA FALSO
# REGRESA A VERDADERO (True)  SI EL VALOR ES DISTINTO A CERO (0)
# SI ES DISTINTO DE CADENA VACIA
# TAMBIEN SI ES DISTINTO A Nome
numero_entero = 0
boleano = bool(numero_entero)
print(f'valor boleano de cero 0: {boleano}')

numero_entero = 5
boleano = bool(numero_entero)
print(f'valor boleano de 5: {boleano}') # VERDADERO

cadena = '' # EL LARGO DE LA CADENA ES CERO 0
boleano = bool(cadena)
print(f'valor boleano de cadena vacia: {boleano}')

cadena = 'cadena con  valor'
boleano = bool(cadena)
print(f'valor de la cadena con contenido: {boleano}')

variable = None
boleano = bool(variable)
print(f'valor de la variable tipo Nome: {variable}')