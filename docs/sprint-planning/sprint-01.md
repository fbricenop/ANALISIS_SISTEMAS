# Sprint Planning & Sprint Backlog — Sprint 01 (Flujo Comercial)

- **Duración:** 7 días (Semana 1 de Construcción)
- **Objetivo del Sprint:** Entregar el flujo comercial inicial: captura de solicitudes con validación de imagen (`HU-001`) y cotizador paramétrico/humano con reglas `RN-01`, `RN-03` y `RN-KOK-01` (`HU-002`).
- **Compromiso:** `8 Story Points` (`HU-001`: 5 SP + `HU-002`: 3 SP).

## Sprint Backlog (Desglose de Tareas Técnicas — GitHub Issues)

| ID Tarea | HU Padre | Capa | Descripción Técnica | Responsable | Estado |
| :---: | :---: | :--- | :--- | :--- | :---: |
| **TK-01** | `HU-001` | TK-Frontend | Formulario responsive de registro de solicitud y carga de imagen ($\le 2\text{ MB}$) | Integrante 4 (DEV-2) | Hecho |
| **TK-02** | `HU-001` | TK-Backend | Validación de imagen obligatoria (`RN-01`) y compresión cliente (`RT-01`) | Integrante 3 (DEV-1) | Hecho |
| **TK-03** | `HU-002` | TK-Backend | Motor puro `calcularCotizacionParametrica` en `koki-erp/src/domain/reglasNegocio.ts` | Integrante 3 (DEV-1) | Hecho |
| **TK-04** | `HU-002` | TK-Frontend | Vista `CotizadorApp.tsx` con cálculo en vivo y anticipo mínimo 50% | Integrante 3 (DEV-1) | Hecho |
| **TK-05** | `HU-001/02` | TK-QA | Escenarios BDD `solicitudes.feature` y `cotizaciones.feature` + verificación CI | Integrante 4 (QA) | Hecho |
