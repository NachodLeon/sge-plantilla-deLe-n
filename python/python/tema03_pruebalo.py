# Precio final de un móvil con descuento
precio_original = 299
porcentaje_descuento = 15

descuento = precio_original * porcentaje_descuento / 100
precio_final = precio_original - descuento

print(f'Precio original: {precio_original:.2f} €')
print(f'Descuento ({porcentaje_descuento} %): {descuento:.2f} €')
print(f'Precio final: {precio_final:.2f} €')
