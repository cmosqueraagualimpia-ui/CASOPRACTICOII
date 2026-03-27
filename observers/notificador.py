class Notificador:
    def __init__(self, contexto):
        self.contexto = contexto

    def actualizar(self, pedido):
        mensaje = f"Pedido {pedido.id} ahora está {pedido.estado}"
        self.contexto.enviar(mensaje)