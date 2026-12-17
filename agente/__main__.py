"""Uso:
    python -m agente secuencia        # manda los WhatsApp de la semana que toquen
    python -m agente recordatorios    # recuerda las sesiones diagnóstico de mañana
    python -m agente todo             # las dos cosas
Agrega --prueba para ver qué se enviaría sin mandar nada ni guardar avance.
"""
import argparse
from datetime import datetime
from zoneinfo import ZoneInfo

from . import recordatorios, secuencia
from .config import cargar_env, obtener
from .db import conectar
from .ghl import GHL


class WhatsAppPrueba:
    def enviar_plantilla(self, *a, **k):
        raise RuntimeError("En modo prueba no se envía nada")


def dentro_de_horario():
    tz = ZoneInfo(obtener("TZ", "America/Mexico_City"))
    hora = datetime.now(tz).hour
    return int(obtener("HORA_INICIO", "9")) <= hora < int(obtener("HORA_FIN", "19"))


def main(argv=None):
    p = argparse.ArgumentParser(prog="agente", description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("tarea", choices=["secuencia", "recordatorios", "todo"])
    p.add_argument("--prueba", action="store_true", help="no envía nada")
    args = p.parse_args(argv)

    cargar_env()
    if not args.prueba and not dentro_de_horario():
        print("Fuera del horario de envío (HORA_INICIO a HORA_FIN). No se envía nada.")
        return 0

    ghl = GHL()
    if args.prueba:
        wa = WhatsAppPrueba()
    else:
        from .whatsapp import WhatsApp
        wa = WhatsApp()
    con = conectar()

    if args.tarea in ("secuencia", "todo"):
        print("Secuencia de leads:")
        print("  resumen:", secuencia.correr(ghl, wa, con, prueba=args.prueba))
    if args.tarea in ("recordatorios", "todo"):
        print("Recordatorios de sesión diagnóstico:")
        print("  resumen:", recordatorios.correr(ghl, wa, con, prueba=args.prueba))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
