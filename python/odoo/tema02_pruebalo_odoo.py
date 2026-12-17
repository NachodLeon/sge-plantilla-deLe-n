# Nombre y teléfono del contacto seleccionado
contacto = records[0]
# En Odoo un campo vacío vale False, así que pongo un texto en su lugar
telefono = contacto.phone or 'no tiene teléfono'

raise UserError(f'Contacto: {contacto.name}\nTeléfono: {telefono}')
