# 07. GOBERNANZA DE CONFIGURACIÓN DE SOFTWARE (SCM)
## Proyecto: KOKI-ERP/MES — Mueblería Koki

**Criterio de Rúbrica cubierto:** **Criterio 12** (*Define gobernanza de configuración: repositorio, commits, ramas, control de versiones, líneas base y roles del equipo*).

---

## 1. Repositorio y Estructura de Elementos de Configuración (CI)
- **Repositorio oficial:** `https://github.com/fbricenop/ANALISIS_SISTEMAS.git`
- **Aislamiento de artefactos no versionables (`.gitignore`):**
  - `ESQUELETO_Ver_PIERO/` (repositorio molde externo excluido para evitar conflictos de submódulo).
  - `koki-erp/node_modules/`, `koki-erp/dist/`, `koki-erp/.astro/` (dependencias y compilados regenerables).
- **Elementos de Configuración controlados (CI):**
  - `ESQUEMAS/` — Especificación SRS, reglas `RN-KOK` y Matriz RTM.
  - `DIAGRAMAS_DE_CLASE/` — Modelos DFD y UML (`.drawio` y PDF).
  - `koki-erp/src/` — Código fuente del MVP (dominio, permisos RBAC, persistencia y vistas).
  - `entregbles/` — Expediente formal de gestión, estimaciones, riesgos, auditoría ISO 29110 y guion.

---

## 2. Estrategia de Ramas (GitHub Flow / Trunk-Based Adaptado)

```mermaid
gitGraph
   commit id: "6692319 Init"
   commit id: "efe0736 LB-01 SRS"
   commit id: "2cae5a9 LB-02 UML"
   branch feat/mvp-koki-erp
   commit id: "49ce250 MVP Core"
   commit id: "4ca9cd4 RBAC+CRUD"
   checkout main
   merge feat/mvp-koki-erp tag: "v0.9.0-LB03"
   branch docs/expediente-final
   commit id: "docs: expediente + ISO 29110"
   checkout main
   merge docs/expediente-final tag: "v1.0.0-LB04"
```

- **`main`:** rama protegida con estado siempre estable y compilable (donde se etiquetan las líneas base `LB-XX`).
- **`feat/<modulo>`:** nuevas funcionalidades (ej. `feat/cotizador-rn01`, `feat/rbac-permisos`, `feat/inventario-crud`).
- **`fix/<problema>`:** corrección de defectos detectados en QA.
- **`docs/<documento>`:** actualizaciones de análisis, diagramas y expediente final.
- **Política de integración:** Pull Request con revisión de al menos 1 par (`Integrante 1` o `Integrante 4`) y verificación de `npm.cmd run build` antes de fusionar a `main`.

---

## 3. Convención de Commits y Control de Versiones

### Estándar de Commits (*Conventional Commits*)
Formato obligatorio: `<tipo>(<alcance>): <descripción breve en imperativo>`
- `feat(caja): validar anticipo minimo 50% segun RN-KOK-02`
- `feat(rbac): restringir acciones por rol en Navbar y vistas`
- `fix(inventario): corregir clasificacion de retazos RN-KOK-03`
- `docs(expediente): agregar estimacion IFPUG, PERT y auditoria ISO 29110`

### Versionado Semántico (SemVer `vMAJOR.MINOR.PATCH`)
- `v0.1.0` — Documentación inicial y esquemas de requisitos (`LB-01`).
- `v0.5.0` — Diagramas UML/DFD completos (`LB-02`).
- `v0.9.0` — MVP `koki-erp/` funcional con `localStorage`, RBAC y CRUD completo (`LB-03`).
- `v1.0.0` — Expediente final completo + Auditoría ISO/IEC 29110 (`LB-04`).

---

## 4. Líneas Base (Baselines) y Trazabilidad a Commits Reales

| Línea Base | Tag Sugerido | Alcance Congelado | Commit Real Verificable en `git log` | Estado |
| :---: | :---: | :--- | :--- | :---: |
| **LB-01** | `v0.1.0-srs` | Elicitación, necesidades, RF/RNF y `ESQUEMA_V2` / `ESQUEMA_MAESTRO` | `efe0736` (*ESQUEMA V2: AMBAS UNIDAS*) | Aprobada |
| **LB-02** | `v0.5.0-uml` | Diagramas UML (`RF-01`..`RF-07`, clases, paquetes, despliegue) | `2cae5a9` (*Actualizacion del contexto y carga de diagramas de clase*) | Aprobada |
| **LB-03** | `v0.9.0-mvp` | MVP `koki-erp/` completo con `localStorage`, RBAC y CRUD inventario | `4ca9cd4` (*cambios en el CRUD y CONtrol de acceso real por rol*) | Aprobada |
| **LB-04** | `v1.0.0-final` | Expediente completo en `entregbles/` + Auditoría ISO 29110 + Guion | Commit final de cierre (`docs(entregbles): expediente final`) | En cierre |

> **Observación de mejora continua (Pensamiento Crítico — C18):** Al auditar el historial real de `git log`, se constató que durante las primeras iteraciones rápidas se realizaron commits directos sobre `main` con mensajes informales (`49ce250 funciona!`, `89ba67d huh`). Esta desviación se documenta formalmente en la auditoría ISO/IEC 29110 (`08_AUDITORIA_ISO_29110.md`) y se corrige adoptando la política de ramas, *Conventional Commits* y etiquetado de líneas base desde `LB-04`.

---

## 5. Roles y Responsabilidades en SCM (Equipo de 4 Personas)

| Rol SCM | Integrante | Responsabilidades |
| :--- | :--- | :--- |
| **Gestor de Configuración (CCB Lead)** | Integrante 1 (PM) | Administra ramas protegidas, aprueba fusiones a `main`, crea tags de líneas base (`LB-01`..`LB-04`). |
| **Responsable de Requisitos y Trazabilidad** | Integrante 2 (BA) | Controla cambios en `ESQUEMAS/` y verifica que todo PR referencie su `RF-XXX` / `HU-XX`. |
| **Responsable de Integración Técnica** | Integrante 3 (DEV-1) | Mantiene limpio `koki-erp/src/domain/` y valida que `astro build` pase sin errores. |
| **Responsable de Verificación y Auditoría** | Integrante 4 (QA) | Ejecuta pruebas de aceptación, verifica `.gitignore` y audita cumplimiento frente a ISO/IEC 29110. |
