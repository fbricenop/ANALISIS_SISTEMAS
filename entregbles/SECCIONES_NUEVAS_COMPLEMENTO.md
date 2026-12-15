# AMPLIACIÓN DE ENTREGABLES Y EVIDENCIAS VERIFICABLES (SECCIONES 11 A 15)
*Las siguientes secciones complementan el Informe Unificado base (Secciones 1 a 10) añadiendo exclusivamente los entregables nuevos exigidos por la rúbrica de exposición final (C5, C7/C9 detallado, C11 Refinement, C12 Gobernanza SCM, C13 Auditoría ISO 29110 detallada y Evidencia del MVP implementado), obviando lo ya cubierto en las secciones anteriores.*

---

## 11. ACTA DE ACUERDOS DEL EQUIPO, CONVENCIONES E ÍNDICE DE EVIDENCIAS (CRITERIO 5)

### 11.1. Roles del Equipo (4 Integrantes) y Responsables en la WBS

| Integrante | Rol Principal | Responsabilidades y Paquetes Asignados |
| :--- | :--- | :--- |
| **Integrante 1** *(Reemplazar nombre)* | Líder de Proyecto (PM) & Gestor SCM | Gobierno RUP, coordinación WBS, ramas/commits/líneas base (`LB-01`..`LB-04`) e integración final. |
| **Integrante 2** *(Reemplazar nombre)* | Analista de Negocio & Requisitos (BA / PO) | Elicitación, SRS ISO 29148, Backlog Refinement, validación de reglas `RN` y conteo IFPUG. |
| **Integrante 3** *(Reemplazar nombre)* | Arquitecto UML & Desarrollador Core (DEV-1) | Diagramas UML/DFD, Cotizador, Caja (anticipo 50%), Taller/Despiece y Control de Acceso RBAC. |
| **Integrante 4** *(Reemplazar nombre)* | Desarrollador Frontend, QA & Auditor ISO (DEV-2 / QA) | Despacho, Rastreo Público, Inventario CRUD/Retazos, Riesgos y Auditoría ISO/IEC 29110. |

### 11.2. Acuerdos Operativos y Convenciones Técnicas
1. **Sincronización:** 2 sesiones semanales de 30 min (seguimiento de avance y *Backlog Refinement*) + revisión cruzada (*Peer Review*) antes de marcar cualquier historia como terminada.
2. **Convenciones de codificación e ingeniería:** `RF-XXX` (ISO 29148), `RNF-XXX` (ISO 25010), `RN-XX` / `RN-KOK-XX`, `HU-XX` (INVEST), *Conventional Commits* (`tipo(alcance): descripción`) y versionado semántico SemVer (`vMAJOR.MINOR.PATCH`).
3. **Aislamiento de referencias:** El repositorio molde externo (`ESQUELETO_Ver_PIERO/`) y carpetas de compilación (`koki-erp/node_modules/`, `dist/`, `.astro/`) se excluyen mediante `.gitignore`.

### 11.3. Mapa de Evidencias Verificables en el Repositorio

| Artefacto / Evidencia | Ubicación Verificable en `fbricenop/ANALISIS_SISTEMAS` |
| :--- | :--- |
| Entrevistas y diagnóstico inicial | `PREGUNTAS DE ESTRATEGIA KOKI MUEBLES_.pdf`, `Analisis de Sistemas . INICIO-FIN .pdf` |
| Especificación SRS & Matriz RTM | `ESQUEMAS/ESQUEMA_MAESTRO_KOKI.md`, `CONTEXTO/INFORME UNIFICADO...pdf` |
| Diagramas UML y DFD | `DIAGRAMAS_DE_CLASE/*.drawio`, `Diagramas_KOKI_completo.pdf` |
| Expediente por entregable + PPT | `entregbles/00_..09_*.md`, `entregbles/SALIDA_INFORME/EXPOSICION_FINAL_KOKI.pptx` |
| Prototipo MVP funcional ejecutable | `koki-erp/` (`src/domain/reglasNegocio.ts`, `src/domain/permisos.ts`, `src/data/store.ts`, `src/pages/*`) |

---

## 12. EVIDENCIA DE SESIONES DE BACKLOG REFINEMENT Y PUERTAS DoR / DoD (CRITERIO 11)

Complementando el Product Backlog INVEST de la Sección 6.1, el equipo aplicó **Backlog Refinement** continuo bajo dos puertas de calidad:
- **Definition of Ready (DoR):** Historia redactada en formato INVEST, trazada a `RF`/`RN`, con criterios de aceptación verificables y estimada en Story Points.
- **Definition of Done (DoD):** Código tipado en TypeScript sin errores, persistencia operativa, reglas de negocio y permisos RBAC validados, build limpio (`astro build`) y commit en repositorio.

### Registro de Sesiones de Backlog Refinement Ejecutadas

| Sesión | Momento | Decisiones y Ajustes Trazables al Producto |
| :---: | :--- | :--- |
| **Refinement #1** | Fin de Elaboración (Pre-Construcción) | 1) Se descompuso la historia de **Caja/Anticipo**, moviendo la conexión real al OSE SUNAT al Backlog v2 y manteniendo validación estricta DNI/RUC + CDR mock en MVP.<br>2) Para mitigar el riesgo de red externa en taller/demo (`RE-01` / `R-02`), se decidió implementar persistencia **`localStorage` con datos semilla** desacoplada en `store.ts`. |
| **Refinement #2** | Mitad de Construcción | 1) Atendiendo la recomendación de seguridad (`RT-04` / `RNF-02`), se elevó el **Control de Acceso Real por Rol (RBAC)** a prioridad *Must* con candados en navegación y bloqueo efectivo de botones.<br>2) Se amplió el módulo de **Inventario** a **CRUD completo** (crear, editar, eliminar, buscar y filtrar por categoría) y se añadió eliminación de piezas en la Ficha Técnica de Despiece. |

---

## 13. GOBERNANZA DE CONFIGURACIÓN DE SOFTWARE — SCM (CRITERIO 12)

### 13.1. Repositorio, Ramas y Convención de Commits
- **Repositorio oficial:** `https://github.com/fbricenop/ANALISIS_SISTEMAS.git`
- **Estrategia de ramas:** `main` (rama estable protegida para líneas base), `feat/<modulo>` (nuevas funciones), `fix/<defecto>` (correcciones QA) y `docs/<artefacto>` (documentación y expediente).
- **Convención de commits:** *Conventional Commits* (`feat(rbac): ...`, `fix(inventario): ...`, `docs(expediente): ...`) con revisión de pares y verificación de compilación antes de fusionar a `main`.

### 13.2. Líneas Base (Baselines) Trazadas a Commits Reales

| Línea Base | Tag SemVer | Alcance Congelado | Commit Real en `git log` | Estado |
| :---: | :---: | :--- | :--- | :---: |
| **LB-01** | `v0.1.0-srs` | Elicitación, necesidades, RF/RNF y esquemas consolidados | `efe0736` (*ESQUEMA V2: AMBAS UNIDAS*) | Aprobada |
| **LB-02** | `v0.5.0-uml` | Diagramas UML (`RF-01`..`07`, clases, paquetes, despliegue) | `2cae5a9` (*Actualizacion del contexto y carga de diagramas*) | Aprobada |
| **LB-03** | `v0.9.0-mvp` | MVP `koki-erp/` completo con `localStorage`, RBAC y CRUD | `4ca9cd4` (*cambios en el CRUD y CONtrol de acceso real por rol*) | Aprobada |
| **LB-04** | `v1.0.0-final` | Informe Final Unificado, Auditoría ISO 29110, PPT y Guion | Commit de cierre de `entregbles/` | En cierre |

### 13.3. Roles SCM del Equipo
- **Gestor de Configuración (CCB Lead — Integrante 1):** Aprueba fusiones a `main` y etiqueta líneas base `LB-01`..`LB-04`.
- **Responsable de Requisitos (Integrante 2):** Verifica que cada cambio mantenga trazabilidad con `RF`/`HU`.
- **Responsable de Integración (Integrante 3):** Mantiene limpio `koki-erp/src/domain/` y valida `npm.cmd run build`.
- **Responsable QA / Auditoría (Integrante 4):** Verifica `.gitignore`, pruebas de aceptación y cumplimiento ISO 29110.

---

## 14. AUDITORÍA DETALLADA ISO/IEC 29110 (PERFIL BÁSICO VSE) Y PLAN DE MEJORA (CRITERIOS 13 Y 18)

Ampliando la síntesis de la Sección 9.3, se auditó el proceso real del equipo de 4 personas frente a los procesos **PM (Gestión de Proyectos)** y **SI (Implementación de Software)** del Perfil Básico **ISO/IEC 29110**, reconociendo con rigor autocrítico las brechas reales detectadas en el repositorio:

| Actividad ISO 29110 | Evidencia Verificable en Repositorio | Estado | Puntaje | Hallazgo / Brecha Real |
| :---: | :--- | :---: | :---: | :--- |
| **PM.1** Planificación | Informe Unificado (Sec. 2, 7, 8) + `entregbles/01..05` | Cumple | 2 / 2 | Planificación cuantitativa (IFPUG, PERT, Monte Carlo, ISO 16085). |
| **PM.2** Ejecución | `git log` + actas de *Backlog Refinement* (Sec. 12) | Cumple | 2 / 2 | Entregas incrementales verificables en GitHub. |
| **PM.3** Evaluación y Control | `07_GOBERNANZA_CONFIGURACION_SCM.md` + `.gitignore` | **Parcial** | **1 / 2** | **Brecha real:** commits tempranos directos a `main` con mensajes informales (`49ce250 funciona!`, `89ba67d huh`). |
| **PM.4** Cierre | Informe Final Unificado + PPT + Guion 4 personas | Cumple | 2 / 2 | Expediente consolidado y validado. |
| **SI.1** Inicio | `koki-erp/package.json`, `README.md`, Acuerdos (Sec. 11) | Cumple | 2 / 2 | Entorno reproducible en 2 comandos. |
| **SI.2** Requisitos | SRS ISO 29148 + RNF ISO 25010 + RTM 18 eslabones | Cumple | 2 / 2 | Cobertura 100% sin requisitos huérfanos. |
| **SI.3** Diseño | `DIAGRAMAS_DE_CLASE/` + `koki-erp/src/domain/types.ts` | Cumple | 2 / 2 | Separación clara dominio / persistencia / UI. |
| **SI.4** Construcción | `koki-erp/src/components/*` (7 vistas operativas) | Cumple | 2 / 2 | Reglas de negocio, CRUD y RBAC operativos. |
| **SI.5** Integración y Pruebas | Build limpio (`astro build`, 7 páginas, 0 errores) + pruebas manuales | **Parcial** | **1 / 2** | **Brecha real:** faltan pruebas unitarias automatizadas para alcanzar ≥ 70% de cobertura en lógica de negocio. |
| **SI.6** Entrega | `koki-erp/dist/` + `entregbles/SALIDA_INFORME/` | Cumple | 2 / 2 | Entregables compilados, organizados y verificados. |
| **TOTAL GLOBAL** | **PM: 7/8 (87.5%) · SI: 11/12 (91.7%)** | **90.0%** | **18 / 20** | **Nivel Maduro para MVP Académico** |

### Plan de Mejora Continua (Acciones Correctivas)
- **MC-01 (cierre de PM.3):** Activar protección de rama `main`, exigir Pull Requests y aplicar estrictamente *Conventional Commits* + tags `LB-XX`.
- **MC-02 (cierre de SI.5):** Implementar suite de pruebas automatizadas (`node:test` / Vitest) sobre `src/domain/reglasNegocio.ts` y `permisos.ts`.
- **MC-03 (escalabilidad v2):** Sustituir `src/data/store.ts` (`localStorage`) por adaptador API REST + PostgreSQL sin modificar el motor de reglas ni las vistas.

---

## 15. EVIDENCIA DEL MVP FUNCIONAL IMPLEMENTADO (`koki-erp/`)

Como cierre práctico de la recomendación de la Sección 10 (*"Extender la autenticación por roles RBAC"*), se implementó y compiló el prototipo ejecutable **`koki-erp/`** (Astro 7 + React 19 + Tailwind CSS v4 + TypeScript estricto + persistencia `localStorage`):

| Módulo / Ruta | Archivo Principal | Reglas y Capacidades Verificadas |
| :--- | :--- | :--- |
| **`/` (Dashboard KPIs)** | `src/components/DashboardResumen.tsx` | Ingresos cobrados, cuentas por cobrar, pedidos en proceso y alertas críticas. |
| **`/cotizador`** | `src/components/CotizadorApp.tsx` | Cálculo paramétrico en tiempo real (`reglasNegocio.ts`) con planchas, merma, herrajes, mano de obra, margen y anticipo mínimo 50%. |
| **`/caja`** | `src/components/CajaApp.tsx` | Bloqueo automático si anticipo `< 50%`, validación fiscal DNI (8) / RUC (11), comprobante mock SUNAT, descuento de stock y generación de OT + código de rastreo. |
| **`/taller`** | `src/components/TallerApp.tsx` | Tablero de estados de fabricación + Ficha Técnica de Despiece editable (añadir/eliminar piezas) e imprimible. |
| **`/despacho`** | `src/components/DespachoApp.tsx` | Hoja de ruta con volumen `m³`, cobro de saldo contra entrega y bloqueo de entrega si saldo `> 0`. |
| **`/inventario`** | `src/components/InventarioApp.tsx` | **CRUD completo** (crear, editar, eliminar, buscar, filtrar por categoría), alertas de stock mínimo y clasificación automática de retazos (`> 0.50×0.50m`). |
| **`/rastreo`** | `src/components/RastreoApp.tsx` | Portal público por código (`KOKI-2026`) o DNI sin exponer montos internos. |
| **Seguridad RBAC** | `src/domain/permisos.ts`, `src/components/Navbar.tsx`, `BannerRBAC.tsx` | 4 roles operativos (`ADMIN`, `VENDEDOR_CAJA`, `CARPINTERO`, `TRANSPORTISTA`) con candados visuales y bloqueo efectivo de acciones restringidas. |
