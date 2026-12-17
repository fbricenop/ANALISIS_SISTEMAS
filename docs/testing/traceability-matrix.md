# Matriz de Trazabilidad de Requisitos (RTM) — Mueblería Koki

Trazabilidad bidireccional desde la Necesidad Cruda hasta el Archivo `.feature`, Componente de Código y Workflow CI para los **3 requerimientos más relevantes (`HU-001`, `HU-002`, `HU-003`)** y módulos complementarios:

| Necesidad | RF / RNF | Regla RN | Historia | Sprint | Feature BDD | Componente Implementado (`koki-erp/`) | Workflow CI |
| :---: | :---: | :---: | :---: | :---: | :--- | :--- | :--- |
| `N-002`, `N-003` | `RF-01`, `RNF-01` | `RN-01` | **HU-001** | Sprint 01 | `tests/features/solicitudes.feature` | `src/components/CotizadorApp.tsx` | `gherkin-tests.yml` |
| `N-002`, `N-003` | `RF-02`, `RNF-01` | `RN-03`, `RN-KOK-01` | **HU-002** | Sprint 01 | `tests/features/cotizaciones.feature` | `src/domain/reglasNegocio.ts` | `gherkin-tests.yml` |
| `N-004`, `N-006`, `N-007` | `RF-03`, `RF-05` | `RN-02`, `RN-KOK-02`, `RN-07` | **HU-003** | Sprint 02 | `tests/features/pedidos.feature` | `src/components/CajaApp.tsx`, `src/data/store.ts` | `ci.yml` + `gherkin-tests.yml` |
| `N-005` | `RF-04` | `RN-04`, `RN-KOK-03` | **HU-004** | Sprint 02 | `docs/testing/test-plan.md` | `src/components/InventarioApp.tsx` | `ci.yml` |
| `N-001` | `RNF-02` | RBAC | Transversal | Sprint 02 | `tests/bdd/run-bdd.mjs` | `src/domain/permisos.ts`, `src/components/Navbar.tsx` | `ci.yml` + `gherkin-tests.yml` |
