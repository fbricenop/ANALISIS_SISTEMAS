# KOKI-ERP/MES — MVP

Sistema Web de Gestión de Ventas, Cotizaciones Técnicas, Inventario y Control de Producción de Muebles a Medida para **Mueblería Koki** (Tacna, Perú), construido a partir de `ESQUEMAS/ESQUEMA_MAESTRO_KOKI.md`.

## Stack
- **Astro + React + Tailwind CSS v4** (interfaz liviana y mobile-first para cumplir `RNF-002` y `RNF-005`).
- **Motor de reglas de negocio (`src/domain/reglasNegocio.ts`)** que aplica estrictamente `RN-KOK-01` a `RN-KOK-05`.
- **Persistencia local demo (`src/data/seed.ts`)** lista para conectar luego a **Supabase / PostgreSQL**.

## Arranque local
```powershell
cd koki-erp
npm.cmd install
npm.cmd run dev
```
