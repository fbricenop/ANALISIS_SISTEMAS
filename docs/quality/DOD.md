# Definition of Done (DoD) — Puerta de Salida e Integración

Una Historia de Usuario solo pasa a estado **`DONE`** cuando cumple **todos** los siguientes criterios verificables:

- [ ] Código implementado en rama de funcionalidad (`feat/*`) siguiendo arquitectura en 3 capas (`koki-erp/src/`).
- [ ] Pruebas BDD en `tests/features/` y `node tests/bdd/run-bdd.mjs` ejecutadas con **100% de éxito**.
- [ ] Pipeline de Integración Continua en GitHub Actions (`ci.yml` y `gherkin-tests.yml`) en estado **verde**.
- [ ] Reglas de negocio (`RN`) y Control de Acceso por Rol (**RBAC**) verificados sin defectos críticos/altos.
- [ ] Pull Request revisado y aprobado por al menos 1 par (*Peer Review*) usando `.github/pull_request_template.md`.
- [ ] Matriz de trazabilidad (`docs/testing/traceability-matrix.md`) actualizada.
