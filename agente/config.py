"""Lee la configuración del archivo .env (sin dependencias externas)."""
import os
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent


def cargar_env(ruta=None):
    """Carga las variables de .env a os.environ sin pisar las que ya existen."""
    ruta = Path(ruta) if ruta else RAIZ / ".env"
    if not ruta.exists():
        return
    for linea in ruta.read_text(encoding="utf-8").splitlines():
        linea = linea.strip()
        if not linea or linea.startswith("#") or "=" not in linea:
            continue
        clave, valor = linea.split("=", 1)
        os.environ.setdefault(clave.strip(), valor.strip().strip('"').strip("'"))


def obtener(clave, defecto=None, requerido=False):
    valor = os.environ.get(clave, defecto)
    if requerido and not valor:
        raise SystemExit(f"Falta {clave} en el archivo .env")
    return valor
