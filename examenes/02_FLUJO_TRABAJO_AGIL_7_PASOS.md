# 02. FLUJO DE TRABAJO ÁGIL EN 7 PASOS (RUP + SCRUM)
## Sistema Web de Gestión para Mueblería Koki (`KOKI-ERP/MES`)

**Estándares aplicados:** Marco Híbrido **RUP + Scrum** (4 Sprints semanales = 28 días) · **INVEST** · **BDD Gherkin** · **DoR / DoD**  
**Infografía visual asociada:** `imagenes/02_flujo_agil_7_pasos.png`

---

## 1. Diagrama del Flujo de Trabajo Ágil End-to-End

```mermaid
flowchart LR
    P1["1. Product Backlog<br/>N-001..N-007 → HU"] --> P2["2. Refinamiento<br/>INVEST + DoR"]
    P2 --> P3["3. Criterios BDD<br/>Given-When-Then"]
    P3 --> P4["4. GitHub Issues<br/>TK-FE / TK-BE / TK-DB"]
    P4 --> P5["5. Sprint Backlog<br/>Kanban Semanal"]
    P5 --> P6["6. Desarrollo y Testing<br/>Astro+React+TS + BDD"]
    P6 --> P7["7. Pull Request y DoD<br/>Peer Review → develop"]
```

---

## 2. Ejecución Detallada de los 7 Pasos en Mueblería Koki

### Paso 1. Product Backlog (Captura de Necesidades y Creación de Historias)
- **Responsable principal:** Product Owner / Analista de Negocio.
- **Entrada:** Entrevistas y observación de campo (`E-01`) expresadas como necesidades crudas `N-001` a `N-007` de los 7 stakeholders (`ST-001` a `ST-007`).
- **Actividad:** Cada necesidad se formaliza en `RF-01`..`RF-07` (ISO 29148) y se traduce en Historias de Usuario (`HU-01`..`HU-07`) priorizadas por valor de negocio y riesgo (MoSCoW: 6 *Must* + 1 *Should*).
- **Salida verificable:** Product Backlog priorizado de `34 Story Points` con trazabilidad `N-XXX → RF-XX → HU-XX`.

### Paso 2. Refinamiento – INVEST (Puerta DoR: *Definition of Ready*)
- **Responsables:** Product Owner + Equipo de Desarrollo (*The Three Amigos*).
- **Actividad:** En sesiones semanales de *Backlog Refinement* se evalúa cada historia contra los 6 criterios **INVEST** (*Independiente, Negociable, Valiosa, Estimable, Pequeña, Testable*), se negocia el alcance del MVP y se asignan Story Points (escala Fibonacci).
- **Criterios de puerta DoR:**
  1. Enunciado `Como / Quiero / Para` sin ambigüedades ni adjetivos subjetivos.
  2. Reglas de negocio (`RN-01`..`RN-08`) vinculadas explícitamente.
  3. Tamaño $\le 8\text{ SP}$ (si excede, se divide; ej. se separó SUNAT real a v2).
- **Salida verificable:** Historias en estado `READY` listas para especificación BDD.

### Paso 3. Criterios BDD (Redacción de Escenarios Ejecutables *Given – When – Then*)
- **Responsables:** Analista QA + Product Owner + Desarrollador.
- **Actividad:** **Antes de escribir código**, se redactan escenarios en sintaxis declarativa **Gherkin** (`Given-When-Then`) y tablas `Scenario Outline / Examples` para casos borde y rechazos de reglas de negocio (ej. `RN-01` sin imagen, `RN-02` conversión de solicitud `PENDIENTE`, `RN-04` límites del semáforo).
- **Regla de calidad (`OBS-05`):** Prohibido acoplar escenarios a detalles visuales (ej. *"botón azul"*); deben redactarse en lenguaje de dominio.
- **Salida verificable:** Especificaciones ejecutables (*Living Requirements*) adjuntas a cada historia.

### Paso 4. GitHub Issues (Descomposición en Tareas Técnicas)
- **Responsables:** Líder Técnico + Desarrolladores.
- **Actividad:** Cada Historia `READY` se registra como un *Issue* padre en GitHub (`fbricenop/ANALISIS_SISTEMAS`) con sus criterios BDD y se descompone en subtareas técnicas atómicas:
  - **`TK-Frontend`:** Componentes React/Tailwind (`CotizadorApp.tsx`, `CajaApp.tsx`, `InventarioApp.tsx`).
  - **`TK-Backend / Dominio`:** Lógica pura y validaciones (`reglasNegocio.ts`, `permisos.ts`, servicios).
  - **`TK-DB / Persistencia`:** Esquema de datos, índices SQL o capa desacoplada (`store.ts` / `seed.ts`).
- **Salida verificable:** Issues etiquetados (`feat`, `RF-XX`, `Sprint-X`) con trazabilidad directa a commits.

### Paso 5. Sprint Backlog (Planificación Semanal y Tablero Kanban)
- **Responsables:** Scrum Master + Equipo completo.
- **Actividad:** En *Sprint Planning* se seleccionan las historias prioritarias según capacidad del equipo (Sprints de 7 días dentro del horizonte de 28 días) y se distribuyen en el tablero Kanban (`To Do` → `In Progress` → `Code Review` → `QA / BDD` → `Done`):
  - **Sprint 0 (Inicio):** Infraestructura, acuerdos y entorno base.
  - **Sprint 1 (Elaboración):** SRS, UML y arranque de `HU-01` / `HU-02`.
  - **Sprint 2 (Construcción 1):** `HU-03` (Pedido/OT), `HU-04` (Inventario CRUD) y `HU-05` (Caja).
  - **Sprint 3 (Construcción 2):** `HU-06` (Taller Kanban), `HU-07` (Rastreo) y RBAC (`RNF-02`).
  - **Sprint 4 (Transición):** Pruebas UAT, auditoría SQA, cierre `OBS-01..08` y Sign-Off.

### Paso 6. Desarrollo y Testing (Construcción + Validación BDD)
- **Responsables:** Desarrolladores + QA.
- **Actividad:** Implementación en ramas de funcionalidad (`feature/RF01-solicitud`, `feature/rbac-permisos`) con stack **Astro 7 + React 19 + Tailwind CSS v4 + TypeScript estricto**. Cada tarea ejecuta pruebas funcionales contra los escenarios BDD Gherkin y verifica umbrales ISO 25010 (tiempo de respuesta $\le 1.5\text{ s}$, compilación limpia `astro build` con `0` errores).
- **Salida verificable:** Commits semánticos (`feat(caja): validar anticipo minimo`) y evidencia de ejecución QA (`EV-XX`).

### Paso 7. Pull Request y DoD (*Definition of Done*)
- **Responsables:** Par revisor (Líder Técnico / QA) + Gestor SCM.
- **Actividad:** Al completar las tareas de una historia, se abre un **Pull Request (PR)** hacia `develop` / `main`. Solo se aprueba la fusión si cumple el **100% del Definition of Done (DoD)**:
  1. Revisión de código por pares (*Peer Review*) aprobada sin comentarios bloqueantes.
  2. Escenarios BDD positivos y de borde validados (0 defectos críticos/altos).
  3. Reglas de negocio (`RN`) y control de acceso por rol (**RBAC**) verificados.
  4. Compilación de producción (`npm run build`) exitosa y documentación/RTM actualizada.
- **Salida verificable:** PR fusionado, incremento desplegable y línea base actualizada (`LB-01`..`LB-04`).
