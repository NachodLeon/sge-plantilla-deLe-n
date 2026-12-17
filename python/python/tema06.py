cliente = {'name': 'Ana Ruiz', 'email': 'ana@mail.es', 'compras': 3}
cliente['telefono'] = '600111222'     # añadir una clave
cliente['compras'] += 1               # modificar un valor

print(cliente['name'])
print(cliente.get('ciudad', 'sin ciudad'))   # get evita error si no existe
for clave, valor in cliente.items():
    print(f'{clave}: {valor}')
