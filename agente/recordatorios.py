"""Recordatorio por WhatsApp (plantilla de Utilidad) un día antes de la sesión diagnóstico."""
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

from .config import obtener
from .db import ahora_iso
from .whatsapp import normalizar_telefono

DIAS = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]
MESES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto",
         "septiembre", "octubre", "noviembre", "diciembre"]
CANCELADAS = {"cancelled", "canceled", "invalid", "noshow"}


def zona():
    return ZoneInfo(obtener("TZ", "America/Mexico_City"))


def leer_fecha(valor):
    """GoHighLevel puede mandar ISO con zona o milisegundos."""
    if isinstance(valor, (int, float)) or (isinstance(valor, str) and valor.isdigit()):
        return datetime.fromtimestamp(int(valor) / 1000, tz=timezone.utc)
    return datetime.fromisoformat(str(valor).replace("Z", "+00:00"))


def fecha_texto(dt):
    return f"{DIAS[dt.weekday()]} {dt.day} de {MESES[dt.month - 1]}"


def hora_texto(dt):
    h = dt.hour % 12 or 12
    sufijo = "a. m." if dt.hour < 12 else "p. m."
    return f"{h}:{dt.minute:02d} {sufijo}"


def correr(ghl, wa, con, prueba=False, ahora=None, log=print):
    calendario = obtener("GHL_CALENDARIO_DIAGNOSTICO_ID", requerido=True)
    plantilla = obtener("WA_PLANTILLA_RECORDATORIO", "recordatorio_diagnostico")
    tz = zona()
    ahora = (ahora or datetime.now(timezone.utc)).astimezone(tz)
    manana = (ahora + timedelta(days=1)).date()
    inicio = datetime.combine(manana, datetime.min.time(), tz)
    fin = inicio + timedelta(days=1) - timedelta(milliseconds=1)
    resumen = {"enviados": 0, "omitidos": 0, "errores": 0}

    for ev in ghl.citas(calendario, int(inicio.timestamp() * 1000), int(fin.timestamp() * 1000)):
        eid = ev.get("id")
        cuando = leer_fecha(ev.get("startTime")).astimezone(tz)
        if cuando.date() != manana:
            continue
        if (ev.get("appointmentStatus") or "").lower() in CANCELADAS:
            resumen["omitidos"] += 1
            continue
        if con.execute("SELECT 1 FROM recordatorios WHERE event_id=?", (eid,)).fetchone():
            continue
        try:
            c = ghl.contacto(ev["contactId"])
            tel = normalizar_telefono(c.get("phone"))
            if not tel:
                resumen["omitidos"] += 1
                log(f"  - cita {eid}: contacto sin teléfono válido")
                continue
            nombre = (c.get("firstName") or "").strip() or "hola"
            variables = [nombre, fecha_texto(cuando), hora_texto(cuando)]
            if prueba:
                log(f"  [prueba] cita {eid}: enviaría {plantilla} {variables[1:]} a ...{tel[-4:]}")
            else:
                wa.enviar_plantilla(tel, plantilla, variables)
                con.execute("INSERT INTO recordatorios (event_id, enviado) VALUES (?,?)",
                            (eid, ahora_iso()))
                con.commit()
                log(f"  + cita {eid}: recordatorio enviado")
            resumen["enviados"] += 1
        except Exception as e:
            resumen["errores"] += 1
            log(f"  ! cita {eid}: error: {e}")
    return resumen
