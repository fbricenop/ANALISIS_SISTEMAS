# Código Fuente del Sistema (`src/`) — Mueblería Koki (`KOKI-ERP/MES`)

El código fuente completo y ejecutable del MVP web (Astro 7 + React 19 + Tailwind CSS v4 + TypeScript estricto) se encuentra implementado en [`koki-erp/src/`](../koki-erp/src/):

- **Capa de Dominio (`koki-erp/src/domain/`):**
  - `types.ts` — Entidades y tipos del dominio.
  - `reglasNegocio.ts` — Motor puro de reglas `RN-KOK-01`..`RN-KOK-05` y máquina de estados `ME-01`.
  - `permisos.ts` — Matriz declarativa de Control de Acceso Basado en Roles (**RBAC**).
- **Capa de Datos (`koki-erp/src/data/`):**
  - `seed.ts` — Datos iniciales de Mueblería Koki (usuarios por rol, insumos, retazos, pedidos).
  - `store.ts` — Persistencia desacoplada en `localStorage` con CRUD completo.
- **Capa de Presentación (`koki-erp/src/components/` y `koki-erp/src/pages/`):**
  - Dashboard (`/`), Cotizador (`/cotizador`), Caja 50% (`/caja`), Taller/Despiece (`/taller`), Despacho (`/despacho`), Inventario CRUD (`/inventario`) y Rastreo Público (`/rastreo`).
