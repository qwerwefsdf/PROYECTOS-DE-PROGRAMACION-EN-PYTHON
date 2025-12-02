# GENERADOR DE CORREOS ELECTRONICOS
print('Generador de correos electronicos')
# NOMBRE COMPLETO DEL USUARIO
nombre_completo = ' Jimmy Astudillo '
print(f'Nombre de usuario: {nombre_completo}')
# PROCESAR O NORMALIZAR EL NOMBRE DEL USUARIO
# LIMPIAMOS LOS ESPACIOS AL INICIO Y AL FINA
nombre_normalizado = nombre_completo.strip()
#REMPLAZAMOS LOS ESPACIOS EN BLANCO POR PUNTOS
nombre_normalizado = nombre_normalizado.replace(' ','.')
#CONVERTIMOS A MINUSCULAS
nombre_normalizado = nombre_normalizado.lower()
print(f'Nombre usuario normalizado: {nombre_normalizado} ')

#DATOS EMPRESA
nombre_empresa = 'Global Mentoring'
print(f' nombre empresa: {nombre_empresa}')
estencio_dominio = '.com.mx '
print(f'Estencio del dominio: {estencio_dominio}')
# QUITAMOS ESPACIOS EN BLANCO Y CONVERTIMOS EN MAYUSCULAS
nombre_empresa_normalizado = nombre_empresa.replace(' ','' ).lower()
domini_email_normalizado = f'@{nombre_empresa_normalizado}{estencio_dominio}'
print(f'Dominio del email normalizado: {domini_email_normalizado}')
email = f'{nombre_normalizado}{domini_email_normalizado}'
print(f'Email final generado: {email}')