# Criterios de Calidad INVEST — Mueblería Koki

Toda Historia de Usuario en `docs/user-stories/` debe aprobar los 6 criterios antes de pasar al Sprint Backlog:

| Letra | Criterio | Regla de Verificación en Mueblería Koki |
| :---: | :--- | :--- |
| **I** | **Independiente** | Puede desarrollarse y probarse sin bloquear a otra historia del mismo Sprint. |
| **N** | **Negociable** | Describe valor de negocio y deja detalles técnicos abiertos a acuerdo con el dueño. |
| **V** | **Valiosa** | Mitiga directamente una necesidad real (`N-001`..`N-007`) del taller o tienda. |
| **E** | **Estimable** | Tiene tamaño acotado en Story Points (Fibonacci) y mapeo a Puntos de Función (`UFP`). |
| **S** | **Small (Pequeña)** | Máximo `8 SP`; si supera 1 Sprint semanal, se divide (ej. OSE SUNAT real pasó a v2). |
| **T** | **Testable (Verificable)** | Posee escenarios ejecutables BDD Gherkin (`Given - When - Then`) en `tests/features/`. |
