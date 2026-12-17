# Agente-de-ActionCOUCH

Programa para dar seguimiento a los clientes de Action y mandarles recordatorios de eventos, citas y planeación.

- **Messenger**, desde la página de Facebook de Action: para atender a los clientes.
- **WhatsApp Business (Cloud API)**: secuencia semanal para leads y recordatorios de citas.
- **GoHighLevel**: de aquí salen los leads y las citas de la sesión diagnóstico.

## Estado

1. Conexión de cuentas en Meta: sigue la guía [CONEXION.md](CONEXION.md).
2. Hecho: secuencia de WhatsApp para leads y recordatorio de la sesión diagnóstico (`agente/`).
3. Pendiente: servidor y webhook para recibir respuestas (Messenger y WhatsApp).

## Cómo se reparte la secuencia de leads

| Canal | Quién lo envía | Qué manda |
| --- | --- | --- |
| Correo | Workflow de GoHighLevel | Los 8 correos semanales con el tip completo |
| WhatsApp | Este programa | Un mensaje corto 2 días después de cada correo (plantillas en `docs/plantillas_whatsapp.md`) |
| WhatsApp | Este programa | Recordatorio un día antes de la sesión diagnóstico |

El contacto sale de la secuencia en cuanto tiene la etiqueta `diagnostico-agendado`,
`no-interesado` o `cliente` en GoHighLevel.

## Puesta en marcha

1. **Meta:** sigue [CONEXION.md](CONEXION.md) (pasos 2 a 5).
2. **Plantillas:** crea en WhatsApp Manager las 9 plantillas de
   [docs/plantillas_whatsapp.md](docs/plantillas_whatsapp.md) y espera su aprobación.
3. **GoHighLevel:**
   - Crea las etiquetas `lead-sin-diagnostico`, `whatsapp-acepta`, `diagnostico-agendado`,
     `no-interesado` y `cliente`.
   - Pon `whatsapp-acepta` solo a quien aceptó recibir WhatsApp (por ejemplo, con una casilla en tu formulario).
   - En el workflow de los correos, agrega `diagnostico-agendado` cuando se agenda en el calendario de la sesión.
   - Crea un token de Integración Privada (permisos `contacts.readonly`, `contacts.write`,
     `calendars/events.readonly`).
4. **Configuración:** copia `.env.example` como `.env` y llena los valores.
5. **Prueba sin enviar nada:**
   ```
   python3 -m agente todo --prueba
   ```
6. **Envío real, una vez al día** (por ejemplo a las 10:00 con cron):
   ```
   0 10 * * * cd /ruta/al/agente && python3 -m agente todo >> agente.log 2>&1
   ```

Requiere Python 3.9 o superior. No usa bibliotecas externas.
El avance de cada contacto se guarda en `agente.db` (local, nunca se sube).

## Pruebas

```
python3 -m unittest discover -s tests -t .
```

## Configuración

Copia `.env.example` como `.env` y llena los valores.
**Nunca subas el `.env`**, porque contiene tokens. El `.gitignore` ya lo excluye.
Este repositorio es **público**: no pongas aquí datos de clientes ni contraseñas.
