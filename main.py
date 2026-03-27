from models.pedido import Pedido
from observers.notificador import Notificador

from context.notificacion_context import NotificacionContext
from strategies.email_strategy import EmailStrategy
from strategies.sms_strategy import SMSStrategy

# Crear estrategias
email = EmailStrategy()
sms = SMSStrategy()

# Contexto con estrategia inicial
contexto = NotificacionContext(email)

# Crear observador
notificador = Notificador(contexto)

# Crear pedido
pedido = Pedido(1)

# Suscribir observador
pedido.agregar_observador(notificador)

# Cambio de estado (Email)
pedido.cambiar_estado("enviado")

# Cambiar estrategia dinámicamente
contexto.set_estrategia(sms)

# Nuevo cambio (SMS)
pedido.cambiar_estado("entregado")