# Actores y Stakeholders del Sistema — Mueblería Koki

| ID | Actor / Stakeholder | Rol en Mueblería Koki | Interés Principal en el Sistema | Permisos RBAC |
| :---: | :--- | :--- | :--- | :--- |
| **ST-001** | Dueño / Administrador | Gestión General | Controlar ventas, caja, inventario y alertas sin cuadernos físicos. | `ADMIN` (Total) |
| **ST-002** | Cotizador Humano | Definición de Precios | Revisar solicitudes con foto obligatoria y fijar precio final (`RN-03`). | `ADMIN` / `VENDEDOR_CAJA` |
| **ST-003** | Vendedor / Empleado | Atención Comercial | Registrar solicitudes (`RF-01`), cotizar y convertir a pedido (`RF-03`). | `VENDEDOR_CAJA` |
| **ST-004** | Carpintero de Taller | Producción | Recibir fichas de despiece claras y avanzar estados en tablero Kanban (`RF-06`). | `CARPINTERO` |
| **ST-005** | Cliente | Usuario Final | Consultar el avance de su mueble en `/rastreo` con código único sin llamar (`RF-07`). | Público (Solo consulta) |
| **ST-006** | Cajera / Contabilidad | Control Financiero | Validar anticipos ≥ 50%, registrar pagos y emitir comprobantes (`RF-05`). | `VENDEDOR_CAJA` |
| **ST-007** | Transportista / Admin TI | Logística y Soporte | Gestionar hoja de ruta con saldo 0 (`RN-KOK-05`) y disponibilidad web. | `TRANSPORTISTA` / `ADMIN` |
