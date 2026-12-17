# Plan de Pruebas (V&V y BDD) — Mueblería Koki

## 1. Estrategia de Verificación y Validación (IEEE Std 1012)
- **Verificación (¿construimos el sistema correctamente?):** compilación estricta TypeScript/Astro (`ci.yml`) y ejecución automatizada de la suite BDD (`gherkin-tests.yml` → `node tests/bdd/run-bdd.mjs`).
- **Validación (¿construimos el sistema correcto?):** pruebas de aceptación con los 4 roles operativos (`ADMIN`, `VENDEDOR_CAJA`, `CARPINTERO`, `TRANSPORTISTA`) y portal público `/rastreo`.

## 2. Casos de Prueba Principales (Vinculados a Escenarios BDD)

| ID Prueba | Historia | Feature Gherkin | Escenario Validado | Criterio de Éxito |
| :---: | :---: | :--- | :--- | :--- |
| **CP-SOL-01** | `HU-001` | `tests/features/solicitudes.feature` | Registro con imagen válida y rechazo sin foto / `> 2 MB` | 100% escenarios verdes |
| **CP-COT-01** | `HU-002` | `tests/features/cotizaciones.feature` | Cálculo paramétrico `RN-KOK-01` y rechazo de precio $\le 0$ | Exactitud `Decimal(10,2)` |
| **CP-PED-01** | `HU-003` | `tests/features/pedidos.feature` | Conversión con anticipo $\ge 50\%$ y bloqueo de estados no cotizados | 0 órdenes huérfanas |
| **CP-RBAC-01** | Transversal | `koki-erp/src/domain/permisos.ts` | Restricción de módulos por rol (`RNF-02` / `RNF-004`) | Bloqueo efectivo en UI |
