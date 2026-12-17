def tiene_datos(partner):
    """True si el contacto tiene email y teléfono."""
    return bool(partner.email and partner.phone)

lineas = []
for contacto in records:
    estado = 'datos completos' if tiene_datos(contacto) else 'faltan datos'
    lineas.append(f'{contacto.name}: {estado}')

raise UserError('\n'.join(lineas))
