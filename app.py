from flask import Flask, render_template, request

from models.pedido import Pedido
from observers.notificador import Notificador

from context.notificacion_context import NotificacionContext
from strategies.email_strategy import EmailStrategy
from strategies.sms_strategy import SMSStrategy
from strategies.push_strategy import PushStrategy

app = Flask(__name__)

# Instancias globales
pedido = Pedido(1)

email = EmailStrategy()
sms = SMSStrategy()
push = PushStrategy()

contexto = NotificacionContext(email)
notificador = Notificador(contexto)

pedido.agregar_observador(notificador)


@app.route("/", methods=["GET", "POST"])
def index():
    mensaje = ""

    if request.method == "POST":
        estado = request.form["estado"]
        canal = request.form["canal"]

        # Cambiar estrategia
        if canal == "email":
            contexto.set_estrategia(email)
        elif canal == "sms":
            contexto.set_estrategia(sms)
        else:
            contexto.set_estrategia(push)

        pedido.cambiar_estado(estado)
        mensaje = f"Pedido actualizado a '{estado}' usando {canal}"

    return render_template("index.html", mensaje=mensaje)


if __name__ == "__main__":
    app.run(debug=True)