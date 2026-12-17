# Plantillas de WhatsApp para la secuencia de leads

Estas plantillas se crean en WhatsApp Manager y deben estar **aprobadas por Meta**
antes de usarse. Los nombres deben coincidir con `agente/secuencia.py`.

- Idioma: Español (México), código `es_MX`.
- `{{1}}` = nombre del contacto (lo llena el programa desde GoHighLevel).
- Botón: **Visitar sitio web** con la URL de tu calendario de GoHighLevel
  (texto del botón: "Agendar sesión").
- En las de Marketing agrega también el botón de **Detener promociones** que ofrece Meta.
- Solo se envían a contactos que aceptaron recibir WhatsApp
  (etiqueta `whatsapp-acepta` en GoHighLevel).

Las de Marketing van una semana después del correo del mismo número, para que
el WhatsApp refuerce lo que el correo ya explicó.

---

## Categoría Marketing (secuencia semanal)

### `lead_tip_1` · Las 5 palancas
Hola {{1}}, soy Daniela de ActionCoach. Esta semana te mandé por correo un ejercicio rápido: califica del 1 al 10 tus prospectos, conversión, compras por cliente, venta promedio y margen. La más baja es tu mayor oportunidad. ¿Cuál te salió? Si quieres revisarlo conmigo, agenda tu sesión diagnóstico sin costo.

### `lead_tip_2` · Antes de gastar en publicidad
Hola {{1}}, un tip rápido: pregunta a cada cliente nuevo cómo se enteró de ti durante 4 semanas. Así sabrás qué canal te trae clientes y cuál solo consume presupuesto. En tu sesión diagnóstico lo revisamos con tus números.

### `lead_tip_3` · Tres preguntas para cerrar más ventas
Hola {{1}}, antes de presentar tu oferta pregunta: ¿qué te llevó a buscarnos ahora?, ¿qué pasa si no lo resuelves en 3 meses? y ¿qué haría que fuera una gran decisión? Pruébalo con tus próximos 10 prospectos. Si quieres que revisemos tu proceso de ventas, agenda tu sesión diagnóstico.

### `lead_tip_4` · Salir de la operación
Hola {{1}}, ¿tu negocio funciona si te vas una semana? Anota todo lo que haces durante 5 días y marca qué solo tú puedes hacer, qué puede hacer tu equipo y qué se puede eliminar. Ahí están tus horas libres. Te ayudo a verlo en tu sesión diagnóstico.

### `lead_tip_5` · Qué pasa en la sesión diagnóstico
Hola {{1}}, en la sesión diagnóstico revisamos dónde está tu negocio, qué palanca te frena más y sales con 2 o 3 prioridades para los próximos 90 días. Es sin costo y no es una presentación de ventas. Elige el horario que te acomode.

### `lead_tip_6` · Un caso real
Hola {{1}}, uno de nuestros clientes empezó igual que tú, con una sesión diagnóstico de una hora. En 90 días ordenó sus números y recuperó horas de su semana. Te conté su caso por correo. ¿Hacemos la tuya?

### `lead_tip_7` · Metas 2027
Hola {{1}}, ¿ya tienes por escrito tus 3 metas de 2027: ventas, utilidad y tiempo personal? Divídelas en trimestres y revísalas cada 90 días. Si quieres trabajarlas acompañado, el primer paso es tu sesión diagnóstico, donde vemos si Business Academy es para ti.

### `lead_tip_8` · Cierre del ciclo
Hola {{1}}, este es mi último mensaje de la serie. ¿Quieres tu sesión diagnóstico? Responde SÍ y te ayudo a agendar, DESPUÉS si prefieres que te escriba en otro momento, o NO si por ahora no te interesa. Gracias por leerme.

---

## Categoría Utilidad (recordatorio de la cita)

### `recordatorio_diagnostico`
Hola {{1}}, te recordamos tu sesión diagnóstico con ActionCoach el {{2}} a las {{3}}. Responde 1 para confirmar o 2 para reprogramar.

- `{{2}}` = fecha (ej. "jueves 14 de enero")
- `{{3}}` = hora (ej. "10:00 a. m.")
