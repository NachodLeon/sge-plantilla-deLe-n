# float() no admite la coma decimal
texto = '12,5'

try:
    numero = float(texto)
except ValueError as error:
    print(f'Error al convertir: {error}')
    numero = float(texto.replace(',', '.'))

print(f'Número convertido: {numero}')
