class Pedido:
    def __init__(self, id):
        self.id = id
        self.estado = "creado"
        self.observadores = []

    def agregar_observador(self, observador):
        self.observadores.append(observador)

    def cambiar_estado(self, nuevo_estado):
        self.estado = nuevo_estado
        self.notificar()

    def notificar(self):
        for obs in self.observadores:
            obs.actualizar(self)