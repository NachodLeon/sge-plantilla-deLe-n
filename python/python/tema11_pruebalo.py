IVA = 0.21

def precio_final(precio, descuento=0):
    """Aplica el descuento (en tanto por ciento) y después el IVA."""
    rebajado = precio * (1 - descuento / 100)
    return round(rebajado * (1 + IVA), 2)

print(f'Sin descuento: {precio_final(200):.2f} €')
print(f'Con 25 % de descuento: {precio_final(200, descuento=25):.2f} €')
