import sqlite3
import unittest
from datetime import datetime, timedelta, timezone

from agente import db, recordatorios, secuencia
from agente.whatsapp import normalizar_telefono


class GHLFalso:
    def __init__(self, contactos=(), citas=(), detalle=None):
        self._contactos = list(contactos)
        self._citas = list(citas)
        self._detalle = detalle or {}
        self.etiquetas = []

    def contactos_con_etiqueta(self, etiqueta):
        return iter(self._contactos)

    def contacto(self, cid):
        return self._detalle[cid]

    def agregar_etiqueta(self, cid, etiqueta):
        self.etiquetas.append((cid, etiqueta))

    def citas(self, cal, ini, fin):
        return self._citas


class WAFalso:
    def __init__(self):
        self.enviados = []

    def enviar_plantilla(self, tel, plantilla, variables):
        self.enviados.append((tel, plantilla, variables))


def contacto(cid="c1", tags=("lead-sin-diagnostico", "whatsapp-acepta"), phone="+529611234567"):
    return {"id": cid, "firstName": "Ana", "phone": phone, "tags": list(tags)}


class PruebasSecuencia(unittest.TestCase):
    def setUp(self):
        self.con = db.conectar(":memory:")
        self.t0 = datetime(2027, 1, 4, 16, tzinfo=timezone.utc)

    def test_telefono(self):
        self.assertEqual(normalizar_telefono("+52 (961) 123-4567"), "529611234567")
        self.assertEqual(normalizar_telefono("9611234567"), "529611234567")
        self.assertIsNone(normalizar_telefono("123"))

    def test_ocho_semanas(self):
        ghl, wa = GHLFalso([contacto()]), WAFalso()
        for dia in range(0, 60):
            secuencia.correr(ghl, wa, self.con, ahora=self.t0 + timedelta(days=dia), log=lambda *_: None)
        self.assertEqual([e[1] for e in wa.enviados], secuencia.PLANTILLAS)
        self.assertEqual(wa.enviados[0], ("529611234567", "lead_tip_1", ["Ana"]))
        self.assertEqual(ghl.etiquetas, [("c1", "secuencia-whatsapp-terminada")])

    def test_dias_de_envio(self):
        ghl, wa = GHLFalso([contacto()]), WAFalso()
        dias = []
        for dia in range(0, 60):
            antes = len(wa.enviados)
            secuencia.correr(ghl, wa, self.con, ahora=self.t0 + timedelta(days=dia), log=lambda *_: None)
            if len(wa.enviados) > antes:
                dias.append(dia)
        self.assertEqual(dias, [2, 9, 16, 23, 30, 37, 44, 51])

    def test_omitidos(self):
        sin_ok = contacto("c2", tags=("lead-sin-diagnostico",))
        agendado = contacto("c3", tags=("lead-sin-diagnostico", "whatsapp-acepta", "Diagnostico-Agendado"))
        sin_tel = contacto("c4", phone="")
        ghl, wa = GHLFalso([sin_ok, agendado, sin_tel]), WAFalso()
        r = secuencia.correr(ghl, wa, self.con, ahora=self.t0 + timedelta(days=30), log=lambda *_: None)
        self.assertEqual(r["omitidos"], 3)
        self.assertEqual(wa.enviados, [])

    def test_prueba_no_envia_ni_guarda(self):
        ghl, wa = GHLFalso([contacto()]), WAFalso()
        secuencia.correr(ghl, wa, self.con, prueba=True, ahora=self.t0, log=lambda *_: None)
        self.assertEqual(wa.enviados, [])
        self.assertEqual(self.con.execute("SELECT COUNT(*) FROM secuencia").fetchone()[0], 0)


class PruebasRecordatorios(unittest.TestCase):
    def setUp(self):
        import os
        os.environ["GHL_CALENDARIO_DIAGNOSTICO_ID"] = "cal1"
        os.environ["TZ"] = "America/Mexico_City"
        self.con = db.conectar(":memory:")

    def test_recuerda_cita_de_manana_una_vez(self):
        # Ahora: miércoles 13 ene 2027, 10:00 en Chiapas (16:00 UTC)
        ahora = datetime(2027, 1, 13, 16, tzinfo=timezone.utc)
        citas = [
            {"id": "e1", "contactId": "c1", "startTime": "2027-01-14T10:00:00-06:00", "appointmentStatus": "confirmed"},
            {"id": "e2", "contactId": "c1", "startTime": "2027-01-14T12:00:00-06:00", "appointmentStatus": "cancelled"},
            {"id": "e3", "contactId": "c1", "startTime": "2027-01-15T10:00:00-06:00", "appointmentStatus": "confirmed"},
        ]
        ghl = GHLFalso(citas=citas, detalle={"c1": contacto()})
        wa = WAFalso()
        recordatorios.correr(ghl, wa, self.con, ahora=ahora, log=lambda *_: None)
        recordatorios.correr(ghl, wa, self.con, ahora=ahora, log=lambda *_: None)
        self.assertEqual(wa.enviados, [
            ("529611234567", "recordatorio_diagnostico", ["Ana", "jueves 14 de enero", "10:00 a. m."])
        ])

    def test_fecha_en_milisegundos(self):
        dt = recordatorios.leer_fecha("1799942400000")
        self.assertEqual(dt.tzinfo, timezone.utc)


if __name__ == "__main__":
    unittest.main()
