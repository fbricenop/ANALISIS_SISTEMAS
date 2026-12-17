# 05. TRAZABILIDAD RTM DE 18 ESLABONES Y AUDITORÍA SQA
## Sistema Web de Gestión para Mueblería Koki (`KOKI-ERP/MES`)

**Estándares aplicados:** IEEE Std 1012 (V&V) · ISO/IEC 20246 (Inspección Estática) · IEEE 730 (SQA) · ISO/IEC 29110 (Perfil Básico VSE)  
**Infografía visual asociada:** `imagenes/05_rtm_18_eslabones_sqa.png`

---

## 1. Cadena de Trazabilidad Bidireccional End-to-End (18 Eslabones en 6 Fases)

Ejemplo completo trazado sobre el flujo crítico **Solicitudes y Cotización (`RF-01` / `RF-02`)** de Mueblería Koki:

| Fase | # | Eslabón | Código / Artefacto | Evidencia Verificable en Mueblería Koki |
| :--- | :---: | :--- | :---: | :--- |
| **1. Análisis** | 1 | **NEC** (Necesidad Cruda) | `N-002`, `N-003` | Eliminar solicitudes incompletas y precios inconsistentes por WhatsApp. |
| | 2 | **RF / RNF** (Requisitos Formales) | `RF-01`, `RF-02`, `RNF-01` | Registro con foto obligatoria, precio final humano y respuesta $\le 1.5\text{ s}$. |
| | 3 | **RN** (Regla de Negocio) | `RN-01`, `RN-03` | Foto referencial obligatoria; precio final fijado por cotizador humano. |
| | 4 | **DFD** (Flujo de Datos) | `Proceso 1.0 / 2.0` | Interacción con almacén `D1: Solicitudes_Cotizacion` (balanceado). |
| | 5 | **CU** (Caso de Uso UML) | `CU-01`, `CU-02` | Interfaz de Empleado y Cotizador dentro del límite del sistema. |
| **2. Diseño** | 6 | **MA** (Modelo de Análisis) | `MA-SOL-01` | Clases de análisis: `SolicitudView`, `CotizacionCtrl`, `Solicitud`. |
| | 7 | **DIS** (Modelo de Diseño) | `DIS-SOL-01` | `CotizadorApp.tsx`, `reglasNegocio.ts`, tabla `solicitudes_cotizacion`. |
| **3. Ejecución Ágil** | 8 | **HU** (Historia de Usuario) | `HU-01` (5 SP), `HU-02` (3 SP) | Enunciados INVEST + escenarios BDD Gherkin (*Given-When-Then*). |
| | 9 | **S** (Sprint) | `Sprint 1` / `Sprint 2` | Iteraciones semanales dentro del horizonte de 28 días. |
| | 10 | **TK** (Tarea Técnica) | `TK-01a` (FE), `TK-01b` (BE/DB) | Issues de GitHub descomponiendo UI, validación y persistencia. |
| **4. Código & DevOps** | 11 | **BR/C** (Branch / Commit) | `feature/RF01-sol` · `49ce250` | Rama de funcionalidad con commit semántico vinculado al Issue. |
| | 12 | **PR** (Pull Request) | `PR-01` | Revisión de código por pares (*Peer Review*) aprobada antes de merge. |
| | 13 | **COMP** (Componente) | `COMP-SOL-01` | `koki-erp/src/components/CotizadorApp.tsx` + `src/domain/reglasNegocio.ts`. |
| | 14 | **B** (Build CI/CD) | `Build v1.0.0` | `astro build` verificado: `7 páginas compiladas`, `0` errores TS. |
| **5. QA (V&V)** | 15 | **CP** (Caso de Prueba) | `CP-SOL-01`, `CP-COT-01` | Validación de carga de foto $\le 2\text{ MB}$, cálculo `RN` y rechazo sin foto. |
| | 16 | **EV** (Evidencia QA) | `EV-SOL-01` | Verificación en navegador (`http://localhost:4321`) + build log limpio. |
| **6. Cierre** | 17 | **R/REL + ENV/D** (Release/Env) | `Release v1.0` (`LB-04`) | Empaquetado final `koki-erp/dist/` y repositorio `fbricenop/ANALISIS_SISTEMAS`. |
| | 18 | **AC** (Aceptación / Sign-Off) | `AC-SOL-01` | Dictamen Quality Gate APROBADO y conformidad del proyecto. |

---

## 2. Matriz de Hallazgos SQA (Taxonomía `H-01` a `H-08` / `OBS-01` a `OBS-08`)

| ID Obs. | Código Taxonomía | Categoría del Defecto | Artefacto Afectado | Severidad | Acción Correctiva Aplicada | Estado |
| :---: | :---: | :--- | :--- | :---: | :--- | :---: |
| **OBS-01** | **H-04** | Falla lógica / validación faltante | DFD Nivel 1 / Proc. 3.0 | Alta | Se interpuso subproceso `3.1 Validar Estado Cotizada` antes de crear orden. | **Cerrado** |
| **OBS-02** | **H-02** | *Gold Plating* (fuera de alcance) | Catálogo v1.0 / `RF-08` | Alta | Se eliminó requisito de notificaciones WhatsApp no solicitado en entrevistas. | **Cerrado** |
| **OBS-03** | **H-01** | Alcance incompleto / ambiguo | Ficha del Caso / RTM | Alta | Se completaron todos los campos de alcance (*In/Out Scope*) sin `?`. | **Cerrado** |
| **OBS-04** | **H-08** | RNF subjetivo no medible | `RNF-01` (Rendimiento) | Alta | Se cuantificó bajo ISO 25010: respuesta $\le 1.5\text{ s}$ a `300` usuarios. | **Cerrado** |
| **OBS-05** | **H-06** | Gherkin imperativo (acoplado a UI) | Escenario BDD `HU-01` | Baja | Se refactorizó a estilo declarativo de negocio (sin referencias a colores/clics). | **Cerrado** |
| **OBS-06** | **H-07** | Inconsistencia de tipo de dato | Diagrama de Clases | Alta | Se corrigió `precio_final` de `String` a `Decimal(10,2)`. | **Cerrado** |
| **OBS-07** | **H-05** | Doble contabilización en costos | Registro de Riesgos | Alta | Se eliminó el `+20%` arbitrario aplicando la Matriz de Conciliación P50/P80. | **Cerrado** |
| **OBS-08** | **H-03** | Requisito / regla huérfana en RTM | Matriz RTM (Caja) | Media | Se enlazaron `RN-05` y `RN-06` con `RF-05` logrando 100% de cobertura. | **Cerrado** |

---

## 3. Dictamen Final de Quality Gate y Acta de Sign-Off

| Indicador de Compuerta (*Quality Gate*) | Umbral Exigido | Valor Medido | Cumplimiento |
| :--- | :---: | :---: | :---: |
| Cobertura de Matriz RTM (18 eslabones) | `= 100.0%` | **`100.0%`** (25/25 elementos) | **APROBADO** |
| Defectos Críticos / Altos Abiertos (`OBS`) | `= 0` | **`0`** (8/8 cerrados) | **APROBADO** |
| Volatilidad de Requisitos | `< 10.0%` | **`3.2%`** | **APROBADO** |
| Compilación MVP (`astro build`) | `0 errores` | **`0 errores`** (7 páginas) | **APROBADO** |

> **DICTAMEN FINAL SQA — QUALITY GATE SIGN-OFF: APROBADO.**  
> Se autoriza formalmente el congelamiento de la Línea Base Técnica del Proyecto **Mueblería Koki (`KOKI-ERP/MES v1.0`)** y su liberación para sustentación y evaluación final.
