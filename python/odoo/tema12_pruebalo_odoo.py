# Avisa si algún contacto seleccionado no tiene email
sin_email = [contacto.name for contacto in records if not contacto.email]

if sin_email:
    raise UserError('Faltan emails. Completa la ficha de estos contactos:\n' + '\n'.join(sin_email))

raise UserError('Correcto: todos los contactos seleccionados tienen email.')
