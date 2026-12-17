# Cuántos contactos NO son empresas
Partner = env['res.partner']
personas = Partner.search_count([('is_company', '=', False)])
total = Partner.search_count([])

raise UserError(f'Contactos que no son empresa: {personas} de {total}')
