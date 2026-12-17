"""Envío de plantillas por WhatsApp Business Cloud API."""
import re

from .config import obtener
from .red import pedir


def normalizar_telefono(telefono):
    """'+52 961 123 4567' -> '529611234567'. Devuelve None si no parece válido."""
    if not telefono:
        return None
    digitos = re.sub(r"\D", "", telefono)
    if len(digitos) == 10:  # número mexicano sin lada de país
        digitos = "52" + digitos
    return digitos if 11 <= len(digitos) <= 15 else None


class WhatsApp:
    def __init__(self):
        self.version = obtener("GRAPH_API_VERSION", requerido=True)
        self.phone_id = obtener("WA_PHONE_NUMBER_ID", requerido=True)
        self.token = obtener("WA_ACCESS_TOKEN", requerido=True)
        self.idioma = obtener("WA_IDIOMA", "es_MX")

    def enviar_plantilla(self, telefono, plantilla, variables):
        cuerpo = {
            "messaging_product": "whatsapp",
            "to": telefono,
            "type": "template",
            "template": {
                "name": plantilla,
                "language": {"code": self.idioma},
                "components": [{
                    "type": "body",
                    "parameters": [{"type": "text", "text": str(v)} for v in variables],
                }],
            },
        }
        url = f"https://graph.facebook.com/{self.version}/{self.phone_id}/messages"
        return pedir("POST", url, {"Authorization": f"Bearer {self.token}"}, cuerpo=cuerpo)
