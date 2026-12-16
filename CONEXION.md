# Conexión de cuentas de Action con Meta (Messenger + WhatsApp)

Guía para hacerlo tú mismo. Los tokens e IDs van al archivo `.env`
(copia `.env.example` como `.env`), nunca al chat.

**Orden sugerido:** empieza por el paso 2 (la verificación tarda días) y,
mientras se aprueba, avanza con los pasos 3 a 6.

---

## Paso 1. Lo que necesitas tener a la mano
- Ser administrador (con control total) de la página de Facebook de Action.
- Datos fiscales de la empresa: RFC, constancia de situación fiscal,
  comprobante de domicilio a nombre de la empresa.
- Un sitio web o dominio de Action (aunque sea sencillo) y un correo del dominio si es posible.
- Un número de teléfono para WhatsApp Business API.
  **Importante:** si es el número que ya usan en la app de WhatsApp Business,
  avísame antes de registrarlo: el trámite es distinto (migración/coexistencia).
- Una URL de política de privacidad (si no tienen, te la redacto).

## Paso 2. Portafolio comercial y verificación del negocio
1. Entra a business.facebook.com y crea (o usa) el portafolio comercial de Action.
2. Agrega la página de Facebook de Action al portafolio (Configuración → Cuentas → Páginas).
3. Ve a Configuración → Centro de seguridad → **Verificación del negocio** y sube los documentos.
4. El nombre y domicilio deben coincidir exactamente con los documentos fiscales.

## Paso 3. Crear la app de Meta
1. Entra a developers.facebook.com → Mis apps → Crear app.
2. Tipo / caso de uso: negocio (Business). Ligala al portafolio de Action.
3. Agrega los productos/casos de uso **Messenger** y **WhatsApp**.
4. En Configuración → Básica copia `ID de la app` y `Clave secreta` → `META_APP_ID`, `META_APP_SECRET`.
5. Anota la versión de la Graph API que muestre el panel → `GRAPH_API_VERSION`.

## Paso 4. Messenger (atención a clientes)
1. En la app → Messenger → Configuración de la API: conecta la página de Action.
2. Genera el **token de acceso de la página** → `FB_PAGE_ACCESS_TOKEN`.
3. Copia el ID de la página → `FB_PAGE_ID`.
4. Permisos que se usarán: `pages_messaging`, `pages_manage_metadata`,
   `pages_show_list`, `pages_read_engagement`, y la función **Human Agent**
   (permite responder hasta 7 días después del último mensaje del cliente).
5. Recuerda: en Messenger solo se puede escribir al cliente dentro de 24 h
   desde su último mensaje (7 días si llegó por anuncio Click-to-Messenger,
   o con Human Agent). Por eso los recordatorios irán por WhatsApp.

## Paso 5. WhatsApp Business (recordatorios de citas)
1. En la app → WhatsApp → Configuración de la API: crea o elige la cuenta de
   WhatsApp Business de Action.
2. Agrega el número de teléfono y verifícalo por SMS o llamada.
3. Copia `ID de la cuenta de WhatsApp Business` → `WA_BUSINESS_ACCOUNT_ID`
   y `ID del número de teléfono` → `WA_PHONE_NUMBER_ID`.
4. Token permanente: en business.facebook.com → Usuarios → **Usuarios del sistema**,
   crea uno (administrador), asígnale la app y la cuenta de WhatsApp, y genera
   un token con `whatsapp_business_messaging` y `whatsapp_business_management`
   → `WA_ACCESS_TOKEN`. (El token temporal del panel dura solo 24 h.)
5. Agrega un método de pago en WhatsApp Manager (las plantillas se cobran por mensaje).
6. Crea plantillas de categoría **Utilidad**, en español, por ejemplo:
   - `recordatorio_cita`: "Hola {{1}}, te recordamos tu cita con Action el {{2}} a las {{3}}. Responde 1 para confirmar o 2 para reprogramar."
   - `recordatorio_evento`: "Hola {{1}}, el evento {{2}} es {{3}}. ¡Te esperamos!"
   Espera a que Meta las apruebe.

## Paso 6. Webhook (lo armamos juntos)
- Inventa una frase secreta → `WEBHOOK_VERIFY_TOKEN`.
- La URL HTTPS del webhook saldrá del servidor que programaremos;
  cuando esté lista la registras en Messenger (campos `messages`,
  `messaging_postbacks`) y en WhatsApp (campo `messages`).

## Paso 7. Revisión y modo Live
1. En la app: ícono, categoría, URL de política de privacidad y de eliminación de datos.
2. Solicita **Revisión de la app** para `pages_messaging` y Human Agent
   (piden un video corto mostrando el uso; te ayudo a guionizarlo).
3. Cuando aprueben, cambia la app a modo **Live**.

---

### Pendiente de confirmar en el App Dashboard
- Si los mensajes de utilidad de Messenger están disponibles para México
  (hasta donde sé, no).
- Que las plantillas de utilidad de WhatsApp estén disponibles para tu número mexicano
  (normalmente sí).

Cuando termines los pasos 3, 4 y 5, avísame (sin mandar tokens) y escribo
el servidor, el webhook y la base de clientes.
