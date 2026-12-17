# Empresas entre los contactos seleccionados
empresas = records.filtered(lambda p: p.is_company)
nombres = empresas.mapped('name')

raise UserError(f'Empresas seleccionadas: {len(empresas)}\n' + '\n'.join(nombres))
