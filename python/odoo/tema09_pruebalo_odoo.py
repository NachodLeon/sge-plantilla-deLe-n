# Deja un mensaje en el historial (lanzar SOLO sobre mi contacto de pruebas)
for contacto in records:
    contacto.message_post(body='Revisado por Nacho de León')

action = {
    'type': 'ir.actions.client',
    'tag': 'display_notification',
    'params': {'title': 'Laboratorio Python',
               'message': f'Mensaje añadido a {len(records)} contacto(s)',
               'type': 'success'},
}
