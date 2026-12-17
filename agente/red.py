"""Ayudante mínimo para llamadas HTTP con JSON usando solo la biblioteca estándar."""
import json
import urllib.error
import urllib.parse
import urllib.request


class ErrorAPI(Exception):
    pass


def pedir(metodo, url, headers=None, params=None, cuerpo=None, tiempo=30):
    if params:
        url = f"{url}?{urllib.parse.urlencode(params)}"
    datos = json.dumps(cuerpo).encode("utf-8") if cuerpo is not None else None
    req = urllib.request.Request(url, data=datos, method=metodo)
    req.add_header("Accept", "application/json")
    if datos is not None:
        req.add_header("Content-Type", "application/json")
    for k, v in (headers or {}).items():
        req.add_header(k, v)
    try:
        with urllib.request.urlopen(req, timeout=tiempo) as resp:
            texto = resp.read().decode("utf-8")
            return json.loads(texto) if texto else {}
    except urllib.error.HTTPError as e:
        detalle = e.read().decode("utf-8", "replace")[:500]
        raise ErrorAPI(f"{metodo} {url.split('?')[0]} -> {e.code}: {detalle}") from None
