# Sprint Planning & Sprint Backlog — Sprint 02 (Conversión, Caja, Inventario y RBAC)

- **Duración:** 7 días (Semana 2 de Construcción)
- **Objetivo del Sprint:** Habilitar la conversión atómica de cotización a pedido/orden (`HU-003`), control de caja 50% (`HU-005`), inventario CRUD con semáforo (`HU-004`) y seguridad RBAC (`RNF-02`).
- **Compromiso:** `18 Story Points` (`HU-003`: 8 SP + `HU-004`: 5 SP + `HU-005`: 5 SP).

## Sprint Backlog (Desglose de Tareas Técnicas — GitHub Issues)

| ID Tarea | HU Padre | Capa | Descripción Técnica | Responsable | Estado |
| :---: | :---: | :--- | :--- | :--- | :---: |
| **TK-06** | `HU-003` | TK-Backend | Validación de anticipo $\ge 50\%$ (`RN-KOK-02`) y bloqueo de estados inválidos (`RN-02`) | Integrante 3 (DEV-1) | Hecho |
| **TK-07** | `HU-003` | TK-Frontend | Módulo `CajaApp.tsx` + generación automática de `OT` y código de rastreo `KOKI-XXXX` | Integrante 3 (DEV-1) | Hecho |
| **TK-08** | `HU-004` | TK-Frontend | CRUD completo de insumos, semáforo `RN-04` y clasificación de retazos en `InventarioApp.tsx` | Integrante 4 (DEV-2) | Hecho |
| **TK-09** | `HU-005` | TK-DB | Capa de persistencia `store.ts` (`localStorage` + seed) y liquidación contra entrega (`RN-KOK-05`) | Integrante 1 (PM) | Hecho |
| **TK-10** | Transversal | TK-Backend | Matriz RBAC (`permisos.ts`) + candados en `Navbar.tsx` + pruebas BDD `pedidos.feature` | Integrante 4 (QA) | Hecho |
