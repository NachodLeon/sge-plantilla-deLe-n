# Indica qué contactos seleccionados tienen teléfono
lineas = []
for contacto in records:
    if contacto.phone:
        lineas.append(f'{contacto.name}: SÍ tiene teléfono ({contacto.phone})')
    else:
        lineas.append(f'{contacto.name}: NO tiene teléfono')

raise UserError('\n'.join(lineas))
