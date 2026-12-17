# KOKI-ERP/MES — Sistema Web de Gestión para Mueblería Koki
**Universidad Nacional Jorge Basadre Grohmann (UNJBG) · Escuela Profesional de Ingeniería en Informática y Sistemas (ESIS)**  
**Asignatura:** Análisis de Sistemas (Ciclo 2026-II)

---

## 1. Estructura Oficial del Repositorio

```text
ANALISIS_SISTEMAS/
├── .github/
│   ├── ISSUE_TEMPLATE/
│   │   ├── user-story.yml          # Plantilla HU (INVEST + BDD)
│   │   ├── task.yml                # Plantilla Tarea Técnica (TK)
│   │   └── bug-report.yml          # Plantilla Reporte de Defectos / SQA
│   ├── workflows/
│   │   ├── ci.yml                  # Integración Continua (Build Astro/TS)
│   │   └── gherkin-tests.yml       # Ejecución automática de pruebas BDD
│   ├── CODEOWNERS                  # Asignación de ownership por área
│   └── pull_request_template.md    # Checklist de Definition of Done (DoD)
├── docs/
│   ├── requirements/               # actors.md, epics.md
│   ├── user-stories/               # HU-001.md, HU-002.md, HU-003.md
│   ├── product-backlog/            # backlog.md (34 SP, 84 UFP, P50/P80)
│   ├── sprint-planning/            # sprint-01.md, sprint-02.md
│   ├── testing/                    # test-plan.md, traceability-matrix.md
│   └── quality/                    # INVEST.md, DOR.md, DOD.md
├── tests/
│   ├── features/                   # solicitudes.feature, cotizaciones.feature, pedidos.feature
│   └── bdd/                        # run-bdd.mjs (runner BDD ejecutable en CI)
├── src/                            # Referencia arquitectónica a koki-erp/src/
├── koki-erp/                       # MVP Web funcional (Astro + React + Tailwind + TS)
├── examenes/                       # 5 entregables del examen + 5 infografías PNG
├── entregbles/                     # Expediente final consolidado (PDF 48 págs + PPTX + Guion)
└── README.md
```

---

## 2. Equipo del Proyecto y Roles Asignados en el Repositorio (4 Usuarios)

| # | Usuario / Integrante | Rol en el Repositorio | Responsabilidades Clave |
| :-: | :--- | :--- | :--- |
| **1** | **Integrante 1** (`@fbricenop`) | **Líder de Proyecto (PM) & Gestor SCM** | Gobierno RUP + Scrum, protección de ramas, aprobación de Pull Requests, tags/líneas base (`LB-01`..`LB-04`) y CI/CD (`.github/`). |
| **2** | **Integrante 2** *(Colaborador 2)* | **Analista de Negocio & Product Owner (BA / PO)** | Elicitación, SRS ISO 29148, `docs/requirements/`, `docs/user-stories/`, `docs/product-backlog/`, Backlog Refinement, conteo IFPUG y costeo. |
| **3** | **Integrante 3** *(Colaborador 3)* | **Arquitecto UML & Desarrollador Core (DEV-1)** | Diagramas UML 2.5.1, motor de dominio `koki-erp/src/domain/`, Cotizador (`HU-001`/`HU-002`), Caja 50% (`HU-003`), Taller/Despiece y RBAC. |
| **4** | **Integrante 4** *(Colaborador 4)* | **Desarrollador Frontend & Líder QA (DEV-2 / QA)** | Inventario CRUD (`HU-004`), Despacho, Rastreo, `tests/features/*.feature`, `docs/testing/`, `docs/quality/`, Matriz de Riesgos ISO 16085 y Auditoría SQA. |

---

## 3. Trazabilidad de los 3 Requerimientos Más Relevantes (1.1)
1. **`HU-001` (`RF-01` / `RN-01`):** Registro de solicitud de cotización con foto obligatoria (`docs/user-stories/HU-001.md` → `tests/features/solicitudes.feature`).
2. **`HU-002` (`RF-02` / `RN-03`):** Cotización humana con cálculo paramétrico sugerido (`docs/user-stories/HU-002.md` → `tests/features/cotizaciones.feature`).
3. **`HU-003` (`RF-03` / `RN-02`):** Conversión a pedido (anticipo ≥ 50%), orden de taller y código UUID (`docs/user-stories/HU-003.md` → `tests/features/pedidos.feature`).

---

## 4. Costeo (1.2) y Gestión de Riesgos (1.3)
- **Costeo IFPUG / PERT / Monte Carlo:** `84 UFP` (`8 h/UFP`, `S/ 40/h`) → Base Nominal **P50 = `672 h` (`S/ 26,880`)** → Compromiso Integrado **P80 = `810 h` (`S/ 32,400`)** (`672 h + 54 h mitigaciones + 84 h reserva`, sin doble contabilización). Detalle en [`examenes/03_COSTEO_Y_ESTIMACION_IFPUG_PERT_MONTECARLO.md`](examenes/03_COSTEO_Y_ESTIMACION_IFPUG_PERT_MONTECARLO.md).
- **Matriz de Riesgos ISO/IEC/IEEE 16085:2021:** `12 riesgos` (`RT`, `RG`, `RE`) en matriz `5×5` con umbral `ER ≥ 12` y planes preventivos/contingencia/triggers. Detalle en [`examenes/04_MATRIZ_GESTION_RIESGOS_ISO_16085.md`](examenes/04_MATRIZ_GESTION_RIESGOS_ISO_16085.md).

---

## 5. Ejecución Local y Pruebas BDD

```powershell
# 1. Ejecutar pruebas BDD Gherkin (las mismas de GitHub Actions)
node tests/bdd/run-bdd.mjs

# 2. Levantar el MVP web en http://localhost:4321
cd koki-erp
npm.cmd install
npm.cmd run dev
```
