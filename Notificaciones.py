from abc import ABC, abstractmethod


class Notificacion(ABC):
    @abstractmethod
    def enviar(self):
        pass


class EmailNotificacion(Notificacion):
    def __init__(self, destinatario, asunto, cuerpo):
        self.destinatario = destinatario
        self.asunto = asunto
        self.cuerpo = cuerpo
    
    def enviar(self):
        print(f"Enviando Email a {self.destinatario}")
        print(f"Asunto: {self.asunto}")
        print(f"Cuerpo: {self.cuerpo}\n")


class SMSNotificacion(Notificacion):
    MAX_CARACTERES = 160
    
    def __init__(self, numero, mensaje):
        self.numero = numero
        self.mensaje = mensaje
    
    def enviar(self):
        if len(self.mensaje) > self.MAX_CARACTERES:
            print(f"Error: SMS excede {self.MAX_CARACTERES} caracteres ({len(self.mensaje)} caracteres)")
            return
        
        print(f"Enviando SMS al {self.numero}")
        print(f"Mensaje: {self.mensaje}")
        print(f"Caracteres: {len(self.mensaje)}/{self.MAX_CARACTERES}\n")


if __name__ == "__main__":
    print("=== SISTEMA DE NOTIFICACIONES ===\n")
    
    email = EmailNotificacion(
        "usuario@example.com",
        "Bienvenido",
        "Hola, bienvenido al sistema"
    )
    email.enviar()
    
    sms = SMSNotificacion(
        "+34123456789",
        "Tu código de verificación es: 1234"
    )
    sms.enviar()
    
    sms_largo = SMSNotificacion(
        "+34123456789",
        "Este es un mensaje muy largo que excede los 160 caracteres permitidos por un SMS estándar, por lo que causará un error"
    )
    sms_largo.enviar()