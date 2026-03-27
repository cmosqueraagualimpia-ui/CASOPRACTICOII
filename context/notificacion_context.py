class NotificacionContext:
    def __init__(self, estrategia):
        self.estrategia = estrategia

    def set_estrategia(self, estrategia):
        self.estrategia = estrategia

    def enviar(self, mensaje):
        self.estrategia.enviar(mensaje)