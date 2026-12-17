# Contexto del proyecto (para cualquier sesión de Claude)

## Qué es
Programa de **Action** (empresa en Tuxtla Gutiérrez, Chiapas, México; zona horaria
`America/Mexico_City`) para mandar recordatorios de eventos, citas y planeación,
y dar seguimiento a clientes. Idioma del proyecto y de las respuestas: **español**.

## Decisiones tomadas
- **Messenger** (página de Facebook de Action): atención y captación de clientes.
- **WhatsApp Business Cloud API**: recordatorios de citas, con plantillas de categoría *Utilidad*.
- El dueño configura Meta él mismo siguiendo `CONEXION.md`; Claude solo da instrucciones
  para esa parte y escribe el código.

## Límites de Meta que condicionan el diseño
- Messenger: solo se puede escribir dentro de 24 h desde el último mensaje del cliente
  (7 días con Human Agent o si llegó por anuncio Click-to-Messenger). La empresa no puede
  iniciar la conversación. Las *message tags* antiguas (`CONFIRMED_EVENT_UPDATE`, etc.) ya no sirven.
- Mensajes de utilidad de Messenger: al parecer no disponibles en México; confirmar en el App Dashboard.
- Por eso los recordatorios días antes van por **WhatsApp con plantillas aprobadas**.

## Reglas del repositorio (es PÚBLICO)
- Nunca subir tokens, el `.env`, ni datos de clientes (nombres, teléfonos, citas).
- Los datos de clientes van en una base local ignorada por git (`*.db`).
- Los tokens van solo en `.env` (plantilla: `.env.example`); nunca pedirlos ni pegarlos en el chat.
- Se trabaja directo en la rama `main`.

## Estado (2026-12-16)
- Hecho: guía `CONEXION.md`, `.env.example`, `.gitignore`.
- Esperando al dueño: verificación del negocio y pasos 3 a 5 de la guía.
- Pendiente de saber: qué número de WhatsApp usarán (si es el que ya usan en la app
  WhatsApp Business, el trámite es distinto) y si Action tiene política de privacidad.
- Hecho (código): `agente/` con secuencia semanal de WhatsApp para leads de GoHighLevel
  (plantillas Marketing `lead_tip_1..8`) y recordatorio de sesión diagnóstico (Utilidad).
  Los 8 correos de la secuencia los envía GoHighLevel, no este programa.
- Siguiente paso de código: servidor + webhook (Messenger y WhatsApp) para recibir respuestas.
