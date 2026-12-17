# Nombre y teléfono de 5 contactos con search_read
contactos = env['res.partner'].search_read([], ['name', 'phone'], limit=5)

lineas = []
for contacto in contactos:
    telefono = contacto['phone'] or 'sin teléfono'
    lineas.append(f"{contacto['name']}: {telefono}")

raise UserError('\n'.join(lineas))
