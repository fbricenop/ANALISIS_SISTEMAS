# 08. AUDITORÍA DEL PROCESO FRENTE AL PERFIL BÁSICO ISO/IEC 29110
## Proyecto: KOKI-ERP/MES — Mueblería Koki

**Criterio de Rúbrica cubierto:** **Criterio 13** (*Evalúa el proceso del equipo frente al perfil básico de ISO/IEC 29110 y presenta evidencias verificables*).

---

## 1. Marco de Evaluación
El estándar **ISO/IEC 29110 (Perfil Básico para Pequeñas Entidades — VSE, hasta 25 personas)** se ajusta perfectamente a nuestro equipo de **4 integrantes** y evalúa dos procesos núcleo:
1. **PM (Project Management / Gestión de Proyectos):** `PM.1` Planificación, `PM.2` Ejecución del Plan, `PM.3` Evaluación y Control, `PM.4` Cierre.
2. **SI (Software Implementation / Implementación de Software):** `SI.1` Inicio, `SI.2` Análisis de Requisitos, `SI.3` Diseño Arquitectónico y Detallado, `SI.4` Construcción, `SI.5` Integración y Pruebas, `SI.6` Entrega del Producto.

**Escala de cumplimiento:** `Cumple (2 pts)` · `Parcial (1 pt)` · `No Cumple (0 pts)`.

---

## 2. Matriz de Auditoría — Proceso PM (Gestión de Proyectos)

| Actividad ISO 29110 | Producto de Trabajo Exigido | Evidencia Verificable en el Repositorio | Estado | Puntaje | Observación / Brecha |
| :---: | :--- | :--- | :---: | :---: | :--- |
| **PM.1** Planificación del Proyecto | Plan de Proyecto (alcance, ciclo de vida, EDT, estimaciones, riesgos, cronograma) | `entregbles/01_CICLO_DE_VIDA_RUP.md`, `02_EDT_WBS.md`, `03_ESTIMACION_PUNTOS_FUNCION.md`, `04_ESTIMACION_TRES_PUNTOS_PERT.md`, `05_PLANIFICACION_Y_RIESGOS.md` | **Cumple** | 2 / 2 | Planificación cuantitativa completa y triangulada (IFPUG vs PERT). |
| **PM.2** Ejecución del Plan | Registro de avances, seguimiento de tareas y actas de refinement | `entregbles/06_CRONOGRAMA_Y_BACKLOG_REFINEMENT.md`, `git log` (`10+ commits`) | **Cumple** | 2 / 2 | Seguimiento por Sprints e historial de commits verificable. |
| **PM.3** Evaluación y Control | Control de cambios, gestión de configuración y monitoreo de riesgos | `entregbles/07_GOBERNANZA_CONFIGURACION_SCM.md`, `.gitignore`, matriz de riesgos | **Parcial** | 1 / 2 | Brecha detectada: commits tempranos en `main` sin ramas ni mensajes *Conventional Commits* (`49ce250`, `89ba67d`). |
| **PM.4** Cierre del Proyecto | Registro de aceptación y expediente final organizado | `entregbles/00_INDICE_Y_ACUERDOS.md`, `entregbles/09_GUION_EXPOSICION_4_PERSONAS.md` | **Cumple** | 2 / 2 | Expediente consolidado y listo para sustentación. |
| | **Subtotal Proceso PM** | | **87.5%** | **7 / 8** | |

---

## 3. Matriz de Auditoría — Proceso SI (Implementación de Software)

| Actividad ISO 29110 | Producto de Trabajo Exigido | Evidencia Verificable en el Repositorio | Estado | Puntaje | Observación / Brecha |
| :---: | :--- | :--- | :---: | :---: | :--- |
| **SI.1** Inicio de Implementación | Plan de trabajo técnico y acuerdos de entorno | `koki-erp/README.md`, `koki-erp/package.json`, `00_INDICE_Y_ACUERDOS.md` | **Cumple** | 2 / 2 | Entorno reproducible con Astro + React + TS + `localStorage`. |
| **SI.2** Análisis de Requisitos | Especificación de Requisitos de Software (SRS) y trazabilidad | `ESQUEMAS/ESQUEMA_MAESTRO_KOKI.md` (`RF-001`..`008`, `RNF-001`..`007`, `RN-KOK-01`..`05`, RTM) | **Cumple** | 2 / 2 | Requisitos formalizados bajo ISO 29148 e ISO 25010. |
| **SI.3** Diseño Arquitectónico y Detallado | Diagramas UML/DFD, arquitectura de capas y modelo de dominio | `DIAGRAMAS_DE_CLASE/*.drawio`, `Diagramas_KOKI_completo.pdf`, `koki-erp/src/domain/types.ts` | **Cumple** | 2 / 2 | Separación clara entre dominio (`reglasNegocio.ts`, `permisos.ts`), datos (`store.ts`) y UI. |
| **SI.4** Construcción de Software | Componentes de software implementados conforme al diseño | `koki-erp/src/components/*` (Cotizador, Caja, Taller, Despacho, Inventario CRUD, Rastreo, Dashboard) | **Cumple** | 2 / 2 | Todas las reglas `RN-KOK-01`..`05` y `RNF-004` operativas. |
| **SI.5** Integración y Pruebas | Evidencia de compilación, pruebas funcionales y casos de prueba | Build verificado (`astro build` → 7 páginas, 0 errores) + verificación manual de flujo | **Parcial** | 1 / 2 | Brecha detectada: falta suite de pruebas unitarias automatizadas (`RNF-007` pide ≥ 70% cobertura en lógica de negocio). |
| **SI.6** Entrega del Producto | Producto empaquetado, repositorio limpio y guía de uso | `koki-erp/README.md`, `koki-erp/dist/`, carpeta `entregbles/` | **Cumple** | 2 / 2 | Producto ejecutable localmente en 2 comandos sin dependencias externas. |
| | **Subtotal Proceso SI** | | **91.7%** | **11 / 12** | |

---

## 4. Resultado Global de la Auditoría y Plan de Mejora Continua

- **Nivel de cumplimiento global ISO/IEC 29110 (Perfil Básico):** **`18 / 20 puntos` (`90.0%`)** — Nivel **Satisfactorio / Maduro para MVP académico**.
- **Fortalezas verificadas:** trazabilidad completa desde entrevista (`E-01`) → SRS → UML → Código MVP; motor de reglas de negocio puro y verificable; planificación cuantitativa sólida (IFPUG + PERT + Riesgos).
- **Plan de Acciones Correctivas (para pasar del 90% al 100% en v2):**

| ID Mejora | Brecha Detectada | Acción Correctiva Concreta | Responsable | Plazo |
| :---: | :--- | :--- | :--- | :---: |
| **MC-01** | Commits directos en `main` con mensajes informales (`PM.3`) | Activar protección de rama `main` en GitHub, exigir PR y aplicar *Conventional Commits* + tags `LB-XX`. | Integrante 1 (PM/SCM) | Inmediato (`LB-04`) |
| **MC-02** | Ausencia de tests unitarios automatizados (`SI.5` / `RNF-007`) | Implementar suite `node:test` / Vitest para los 6 casos de prueba RTM (`CP-COT-01`..`CP-DSP-01`) sobre `reglasNegocio.ts`. | Integrante 4 (QA) | Sprint v1.1 |
| **MC-03** | Persistencia limitada a un navegador (`localStorage`) | Reemplazar `src/data/store.ts` por adaptador API REST + PostgreSQL (Neon/Supabase) sin alterar la capa de dominio ni UI. | Integrante 3 (DEV-1) | Versión 2.0 |
