"""Secuencia semanal de WhatsApp para leads que no han tenido sesión diagnóstico.

Reglas:
- Entra quien tiene en GoHighLevel la etiqueta de lead (TAG_LEAD) y la de
  aceptación de WhatsApp (TAG_WHATSAPP), y un teléfono válido.
- Sale (deja de recibir) quien tiene alguna etiqueta de salida: agendó la sesión,
  no le interesa, o ya es cliente.
- El día que el programa ve al contacto por primera vez es su día 0. El WhatsApp
  número N se envía a partir del día 7*(N-1) + DESFASE_DIAS, para que llegue unos
  días después del correo N que manda GoHighLevel.
- Máximo un mensaje por contacto en cada corrida.
"""
from datetime import datetime, timedelta, timezone

from .config import obtener
from .db import ahora_iso
from .whatsapp import normalizar_telefono

PLANTILLAS = [f"lead_tip_{n}" for n in range(1, 9)]


def _lista(valor):
    return [t.strip().lower() for t in valor.split(",") if t.strip()]


def ajustes():
    return {
        "tag_lead": obtener("TAG_LEAD", "lead-sin-diagnostico").lower(),
        "tag_whatsapp": obtener("TAG_WHATSAPP", "whatsapp-acepta").lower(),
        "tags_salida": _lista(obtener(
            "TAGS_SALIDA", "diagnostico-agendado,no-interesado,cliente")),
        "tag_terminada": obtener("TAG_SECUENCIA_TERMINADA", "secuencia-whatsapp-terminada"),
        "desfase": int(obtener("DESFASE_DIAS", "2")),
    }


def paso_pendiente(inicio, paso_actual, ahora, desfase):
    """Devuelve el número del siguiente WhatsApp a enviar (1..8) o None si no toca."""
    if paso_actual >= len(PLANTILLAS):
        return None
    siguiente = paso_actual + 1
    dia_envio = 7 * (siguiente - 1) + desfase
    return siguiente if ahora >= inicio + timedelta(days=dia_envio) else None


def elegible(contacto, a):
    tags = {t.lower() for t in contacto.get("tags") or []}
    if a["tag_whatsapp"] not in tags:
        return False, "sin aceptación de WhatsApp"
    if tags & set(a["tags_salida"]):
        return False, "tiene etiqueta de salida"
    if not normalizar_telefono(contacto.get("phone")):
        return False, "sin teléfono válido"
    return True, ""


def correr(ghl, wa, con, prueba=False, ahora=None, log=print):
    a = ajustes()
    ahora = ahora or datetime.now(timezone.utc)
    resumen = {"enviados": 0, "omitidos": 0, "errores": 0}

    for c in ghl.contactos_con_etiqueta(a["tag_lead"]):
        cid = c["id"]
        nombre = (c.get("firstName") or "").strip() or "hola"
        ok, motivo = elegible(c, a)
        if not ok:
            resumen["omitidos"] += 1
            log(f"  - {cid}: omitido ({motivo})")
            continue

        fila = con.execute("SELECT inicio, paso FROM secuencia WHERE contact_id=?", (cid,)).fetchone()
        if fila is None:
            inicio, paso = ahora, 0
            if not prueba:
                con.execute("INSERT INTO secuencia (contact_id, inicio, paso) VALUES (?,?,0)",
                            (cid, ahora.isoformat(timespec="seconds")))
        else:
            inicio, paso = datetime.fromisoformat(fila[0]), fila[1]

        n = paso_pendiente(inicio, paso, ahora, a["desfase"])
        if n is None:
            if fila is None:
                log(f"  * {cid}: entra a la secuencia; primer WhatsApp en {a['desfase']} días")
            continue
        plantilla = PLANTILLAS[n - 1]
        tel = normalizar_telefono(c.get("phone"))
        if prueba:
            log(f"  [prueba] {cid}: enviaría {plantilla} a ...{tel[-4:]}")
            resumen["enviados"] += 1
            continue
        try:
            wa.enviar_plantilla(tel, plantilla, [nombre])
            con.execute("UPDATE secuencia SET paso=?, ultimo_envio=? WHERE contact_id=?",
                        (n, ahora_iso(), cid))
            if n == len(PLANTILLAS):
                ghl.agregar_etiqueta(cid, a["tag_terminada"])
            resumen["enviados"] += 1
            log(f"  + {cid}: enviado {plantilla}")
        except Exception as e:  # un error con un contacto no detiene a los demás
            resumen["errores"] += 1
            log(f"  ! {cid}: error al enviar {plantilla}: {e}")
        finally:
            con.commit()

    con.commit()
    return resumen
