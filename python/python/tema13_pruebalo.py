class Movil:
    def __init__(self, marca, modelo, precio):
        self.marca = marca
        self.modelo = modelo
        self.precio = precio

    def con_iva(self):
        return self.precio * 1.21


class MovilReacondicionado(Movil):
    def con_iva(self):
        # Parto del precio del padre y le quito un 20 %
        return super().con_iva() * 0.80


moviles = [Movil('Samsung', 'Galaxy S23', 650),
           MovilReacondicionado('Samsung', 'Galaxy S23', 650)]

for movil in moviles:
    print(f'{type(movil).__name__}: {movil.marca} {movil.modelo} -> {movil.con_iva():.2f} €')
