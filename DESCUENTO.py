print('****** descuento de la tienda *******')
MONTO_COMPRA_DESCUENTO = 1000
monto_compra = float(input('cual fue el monto de la compra:'))
eres_miembro = input('eres miembro de la tienda: ')

DESCUENTO = 0

if monto_compra >= MONTO_COMPRA_DESCUENTO and eres_miembro.strip().lower() == 'si':
    descuento = 0.10 # descuento del 10%
elif eres_miembro.strip().lower()== 'si':
    descuento = 0.05 # descuento del 5 %
elif monto_compra >= MONTO_COMPRA_DESCUENTO:
    descuento =0.03 # descuento del 3%
else:
    descuento = 0

    # hacemos los calculos respectivos
if descuento != 0:
    monto_descuento = monto_compra * descuento
    monto_final = monto_compra * monto_descuento
    print(f'felicisdade has obtenido un descuento del $: {descuento*100:.0f}%')
    print(f'Monto de la compra: {monto_descuento:.2f}')
    print(f'monto final de la compra descuento: $ {monto_final:.2f}')
else:
    print(f' no obtuviste ningun tipo de descuento ')
    print(f'te invitamos hacerte miembro  de la tienda')
    print(f'monto final de compra: {monto_compra:.2f}')


