# Calificación según la nota (de 0 a 10)
nota = 8.2

if nota >= 9:
    calificacion = 'Sobresaliente'
elif nota >= 7:
    calificacion = 'Notable'
elif nota >= 5:
    calificacion = 'Aprobado'
else:
    calificacion = 'Suspenso'

print(f'Nota {nota}: {calificacion}')
