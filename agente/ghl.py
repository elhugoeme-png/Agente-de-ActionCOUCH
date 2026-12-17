"""Cliente de GoHighLevel (API v2, services.leadconnectorhq.com).

Usa un token de Integración Privada de la subcuenta con los permisos:
contacts.readonly, contacts.write (para etiquetas) y calendars/events.readonly.
"""
from .config import obtener
from .red import pedir

BASE = "https://services.leadconnectorhq.com"


class GHL:
    def __init__(self, token=None, location_id=None):
        self.token = token or obtener("GHL_TOKEN", requerido=True)
        self.location_id = location_id or obtener("GHL_LOCATION_ID", requerido=True)

    def _h(self, version):
        return {"Authorization": f"Bearer {self.token}", "Version": version}

    def contactos_con_etiqueta(self, etiqueta, por_pagina=100):
        """Devuelve todos los contactos que tienen la etiqueta indicada."""
        pagina = 1
        while True:
            r = pedir("POST", f"{BASE}/contacts/search", self._h("2021-07-28"), cuerpo={
                "locationId": self.location_id,
                "pageLimit": por_pagina,
                "page": pagina,
                "filters": [{"field": "tags", "operator": "eq", "value": etiqueta}],
            })
            contactos = r.get("contacts", [])
            yield from contactos
            if len(contactos) < por_pagina or pagina * por_pagina >= 10000:
                return
            pagina += 1

    def contacto(self, contact_id):
        r = pedir("GET", f"{BASE}/contacts/{contact_id}", self._h("2021-07-28"))
        return r.get("contact", r)

    def agregar_etiqueta(self, contact_id, etiqueta):
        pedir("POST", f"{BASE}/contacts/{contact_id}/tags", self._h("2021-07-28"),
              cuerpo={"tags": [etiqueta]})

    def citas(self, calendar_id, inicio_ms, fin_ms):
        r = pedir("GET", f"{BASE}/calendars/events", self._h("2021-04-15"), params={
            "locationId": self.location_id,
            "calendarId": calendar_id,
            "startTime": str(inicio_ms),
            "endTime": str(fin_ms),
        })
        return r.get("events", [])
