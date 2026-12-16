# Agente-de-ActionCOUCH

Programa para dar seguimiento a los clientes de Action y mandarles recordatorios de eventos, citas y planeación.

- **Messenger**, desde la página de Facebook de Action: para atender a los clientes.
- **WhatsApp Business (Cloud API)**: para los recordatorios de citas.

## Estado

1. Conexión de cuentas en Meta: sigue la guía [CONEXION.md](CONEXION.md).
2. Pendiente: servidor, webhook y base de clientes.

## Configuración

Copia `.env.example` como `.env` y llena los valores.
**Nunca subas el `.env`**, porque contiene tokens. El `.gitignore` ya lo excluye.
Este repositorio es **público**: no pongas aquí datos de clientes ni contraseñas.
