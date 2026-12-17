# Emails de los contactos seleccionados
emails = records.mapped('email')
# Quito los vacíos (False) para poder unir los textos
con_email = [email for email in emails if email]

raise UserError(f'Seleccionados: {len(records)}\n'
                f'Emails:\n' + '\n'.join(con_email))
