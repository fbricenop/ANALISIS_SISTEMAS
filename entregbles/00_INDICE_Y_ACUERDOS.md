# 00. ÍNDICE MAESTRO DE EVIDENCIAS, ACUERDOS Y CONVENCIONES
## Proyecto: KOKI-ERP/MES — Sistema de Gestión Integral para Mueblería Koki (Tacna, Perú)

**Asignatura:** Análisis de Sistemas — ESIS UNJBG (Periodo 2026-II)  
**Repositorio oficial:** `https://github.com/fbricenop/ANALISIS_SISTEMAS`  
**Criterio de Rúbrica cubierto:** **Criterio 5** (*Evidencias y documentación verificables correspondientes al análisis, acuerdos, convenciones y documentación complementaria*).

---

## 1. Índice Maestro del Expediente Final (`entregbles/`)

| Archivo | Contenido Principal | Criterio Rúbrica |
| :--- | :--- | :---: |
| `00_INDICE_Y_ACUERDOS.md` | Índice de evidencias, acta de acuerdos del equipo y convenciones técnicas | C5 |
| `01_CICLO_DE_VIDA_RUP.md` | Definición y justificación del ciclo de vida RUP (4 fases + hitos) | C6 |
| `02_EDT_WBS.md` | Estructura de Desglose del Trabajo (12 paquetes verificables + responsables) | C7 |
| `03_ESTIMACION_PUNTOS_FUNCION.md` | Conteo IFPUG (ILF, EIF, EI, EO, EQ, UFP, VAF, AFP y esfuerzo) | C8 |
| `04_ESTIMACION_TRES_PUNTOS_PERT.md` | Estimación PERT (O, M, P, E, σ, σ²) por paquete de trabajo | C9 |
| `05_PLANIFICACION_Y_RIESGOS.md` | Expediente integrado de planificación, matriz de riesgos y ajuste pesimista | C10 |
| `06_CRONOGRAMA_Y_BACKLOG_REFINEMENT.md` | Product Backlog, sesiones de Backlog Refinement, DoR/DoD y cronograma | C11 |
| `07_GOBERNANZA_CONFIGURACION_SCM.md` | Repositorio, ramas, commits, líneas base (`LB-01`..`LB-04`) y roles | C12 |
| `08_AUDITORIA_ISO_29110.md` | Autoevaluación frente al Perfil Básico ISO/IEC 29110 (`PM` y `SI`) | C13 |
| `09_GUION_EXPOSICION_4_PERSONAS.md` | Guion cronometrado para 4 expositores, diapositivas y banco de preguntas | C1–C4, C14–C20 |

---

## 2. Mapa de Evidencias Verificables en el Repositorio

| Tipo de Evidencia | Ruta Verificable en el Repositorio | Propósito |
| :--- | :--- | :--- |
| **Elicitación y entrevistas** | `PREGUNTAS DE ESTRATEGIA KOKI MUEBLES_.pdf`, `Analisis de Sistemas . INICIO-FIN .pdf` | Evidencias crudas (`E-01`) de necesidades del negocio (`N-001`..`N-008`). |
| **Especificación SRS & RTM** | `ESQUEMAS/ESQUEMA_MAESTRO_KOKI.md`, `ESQUEMAS/ESQUEMA_V2_ANALISIS_KOKI.md` | Requisitos ISO 29148 (`RF-001`..`RF-008`), ISO 25010 (`RNF-001`..`RNF-007`), `RN-KOK-01`..`05` y RTM. |
| **Modelado UML y DFD** | `DIAGRAMAS_DE_CLASE/*.drawio` y `Diagramas_KOKI_completo.pdf` | Casos de uso, actividades, secuencia por RF, clases, paquetes y despliegue. |
| **Guía metodológica** | `CONTEXTO/guia-diagramas-koki.md` | Estándares de modelado y balanceo DFD/UML. |
| **Prototipo MVP funcional** | `koki-erp/` (`src/domain/reglasNegocio.ts`, `src/domain/permisos.ts`, `src/data/store.ts`, `src/pages/*`) | Implementación verificable de `RF-001`..`RF-008`, `RN-KOK-01`..`05`, RBAC (`RNF-004`) y CRUD completo. |
| **Historial de versiones** | `git log` en `fbricenop/ANALISIS_SISTEMAS` | Trazabilidad de evolución desde documentación inicial hasta MVP compilado. |

---

## 3. Acta de Acuerdos del Equipo (4 Integrantes)

**Fecha de acuerdo:** Inicio de Fase de Incepción — Periodo 2026-II  
**Participantes y roles asignados:**

| Integrante | Rol Principal | Responsabilidades Clave |
| :--- | :--- | :--- |
| **Integrante 1** *(Reemplazar nombre)* | Líder de Proyecto (PM) & Gestor SCM | Ciclo de vida RUP, EDT/WBS, gobernanza de repositorio, líneas base e integración final. |
| **Integrante 2** *(Reemplazar nombre)* | Analista de Negocio & Requisitos (BA / PO) | Elicitación, SRS ISO 29148, Reglas `RN-KOK`, Puntos de Función y Backlog Refinement. |
| **Integrante 3** *(Reemplazar nombre)* | Arquitecto UML & Desarrollador Core (DEV-1) | Diagramas UML/DFD, Cotizador (`RF-001`), Caja (`RF-002`), Taller/Despiece (`RF-003`/`RF-004`) y RBAC. |
| **Integrante 4** *(Reemplazar nombre)* | Desarrollador Frontend, QA & Auditor (DEV-2 / QA) | Despacho (`RF-005`), Rastreo (`RF-006`), Inventario CRUD (`RF-007`), PERT/Riesgos y Auditoría ISO 29110. |

### Acuerdos Operativos del Equipo
1. **Reuniones de sincronización:** 2 sesiones semanales de 30 minutos (revisión de avance, impedimentos y *Backlog Refinement*).
2. **Validación cruzada (Peer Review):** Ningún entregable o módulo de código pasa a estado `HECHO` sin revisión de al menos otro integrante del equipo.
3. **Criterio de MVP ejecutable:** Para la fase de validación académica, el MVP (`koki-erp/`) opera con persistencia `localStorage` y datos semilla realistas para eliminar dependencias externas en vivo, manteniendo la arquitectura desacoplada lista para migrar a PostgreSQL/Supabase.
4. **Aislamiento de referencias:** Repositorios de referencia externos (`ESQUELETO_Ver_PIERO/`) se excluyen mediante `.gitignore` para no contaminar el historial ni el alcance del proyecto propio.

---

## 4. Convenciones Técnicas Adoptadas

| Elemento | Convención Oficial | Ejemplo |
| :--- | :--- | :--- |
| **Requisitos Funcionales** | `RF-XXX` bajo sintaxis ISO/IEC/IEEE 29148 | `RF-001` |
| **Requisitos No Funcionales** | `RNF-XXX` cuantificados bajo ISO/IEC 25010:2023 | `RNF-004` |
| **Reglas de Negocio** | `RN-KOK-XX` separadas de los requisitos | `RN-KOK-02` |
| **Paquetes de Trabajo (WBS)** | `PT-XX` numerados secuencialmente | `PT-06` |
| **Casos de Uso / Prueba** | `CU-XX` y `CP-MOD-XX` | `CU-02`, `CP-VTA-02` |
| **Commits (estándar adoptado)** | `tipo(alcance): descripción imperativa` | `feat(rbac): aplicar control por rol` |
| **Versionado / Líneas Base** | SemVer `vMAJOR.MINOR.PATCH` + `LB-XX` | `v1.0.0` (`LB-04`) |
| **Código fuente MVP** | TypeScript estricto + Astro + React + Tailwind v4 | `src/domain/reglasNegocio.ts` |
