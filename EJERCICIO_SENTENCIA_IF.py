

print('**** Revicion de un valor positivo******')

# int = tipo de dato entero
# input = solicitar datos
numeroo = int(input('por favor ingrese un numero:'))

if numeroo > 0:
    print(f'Es un numero positivo:  {numeroo}')
elif numeroo < 0:
    print(f'Es un numero negativo:  {numeroo}')
else:
    print(f'Es cero {numeroo}')

