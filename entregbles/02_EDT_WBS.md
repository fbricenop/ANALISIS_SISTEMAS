# 02. ESTRUCTURA DE DESGLOSE DEL TRABAJO (EDT / WBS)
## Proyecto: KOKI-ERP/MES — Mueblería Koki

**Criterio de Rúbrica cubierto:** **Criterio 7** (*Presenta una EDT/WBS coherente, descompuesta en paquetes de trabajo verificables, con responsables e hitos*).

---

## 1. Diagrama Jerárquico de la EDT / WBS

```mermaid
flowchart TD
    ROOT["1.0 PROYECTO KOKI-ERP/MES<br/>Mueblería Koki (187 h)"]
    ROOT --> F1["1.1 Incepción<br/>(Hito LCO)"]
    ROOT --> F2["1.2 Elaboración<br/>(Hito LCA)"]
    ROOT --> F3["1.3 Construcción MVP<br/>(Hito IOC)"]
    ROOT --> F4["1.4 Transición y Cierre<br/>(Hito PR)"]

    F1 --> PT01["PT-01: Elicitación y Alcance"]
    F1 --> PT02["PT-02: Especificación SRS y RN"]

    F2 --> PT03["PT-03: Modelado DFD y UML"]
    F2 --> PT04["PT-04: Arquitectura, RTM y Planificación"]

    F3 --> PT05["PT-05: Base Técnica y Motor RN-KOK"]
    F3 --> PT06["PT-06: Cotizador (RF-001) y Caja (RF-002)"]
    F3 --> PT07["PT-07: Taller y Despiece (RF-003/004)"]
    F3 --> PT08["PT-08: Despacho, Rastreo y KPIs (RF-005/006/008)"]
    F3 --> PT09["PT-09: Almacén CRUD y Retazos (RF-007)"]
    F3 --> PT10["PT-10: Seguridad RBAC (RNF-004) y QA"]

    F4 --> PT11["PT-11: Auditoría ISO 29110 y SCM"]
    F4 --> PT12["PT-12: Demo Final y Sustentación"]
```

---

## 2. Diccionario de Paquetes de Trabajo Verificables

Cada paquete de trabajo (`PT-XX`) tiene un **entregable concreto**, un **criterio de verificación objetivo**, un **responsable único** (regla del 100% de responsabilidad) y un **hito asociado**.

| Código | Fase | Paquete de Trabajo | Entregable Verificable | Criterio de Aceptación / Verificación | Responsable | Hito |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: |
| **PT-01** | Incepción | Elicitación, entrevistas y delimitación del alcance | Actas de entrevista (`E-01`), matriz de stakeholders (`ST-001`..`07`) y ficha de alcance | 100% de stakeholders identificados; alcance In/Out Scope documentado | Integrante 2 (BA) | **H1 (LCO)** |
| **PT-02** | Incepción | Especificación SRS y Reglas de Negocio | `RF-001`..`RF-008` (ISO 29148), `RNF-001`..`RNF-007` (ISO 25010), `RN-KOK-01`..`05` | Todos los RF redactados con plantilla ISO 29148 y RNF con métricas medibles | Integrante 2 (BA) | **H1 (LCO)** |
| **PT-03** | Elaboración | Modelado DFD y UML completo | DFD (0.0, 0, 1) + UML (Casos de Uso, Secuencia, Actividades, Estados, Clases) en `DIAGRAMAS_DE_CLASE/` | Balanceo DFD verificado y 100% de RF cubiertos en diagramas | Integrante 3 (DEV-1) | **H2 (LCA)** |
| **PT-04** | Elaboración | Arquitectura, Matriz RTM y Planificación Cuantitativa | Diagrama de Despliegue, Matriz RTM, PF (IFPUG), PERT y Matriz de Riesgos | Cero requisitos huérfanos en RTM; fórmulas PF y PERT cuadradas | Integrante 1 (PM) | **H2 (LCA)** |
| **PT-05** | Construcción | Base técnica, dominio TS, motor `RN-KOK` y `localStorage` | Proyecto `koki-erp/`, `types.ts`, `reglasNegocio.ts`, `seed.ts`, `store.ts` | Motor de reglas compilando en TS estricto y datos semilla cargando en local | Integrante 3 (DEV-1) | **H3 (Sprint 1)** |
| **PT-06** | Construcción | Módulo Cotizador Paramétrico y Ventas/Caja 50% | Rutas `/cotizador` y `/caja` (`CotizadorApp.tsx`, `CajaApp.tsx`) | Calcula `RN-KOK-01` en vivo; rechaza anticipo `< 50%` (`RN-KOK-02`) y valida DNI/RUC (`RN-KOK-04`) | Integrante 3 (DEV-1) | **H3 (Sprint 1)** |
| **PT-07** | Construcción | Módulo Taller, Estados `ME-01` y Ficha de Despiece | Ruta `/taller` (`TallerApp.tsx`) | Avanza estados `ME-01` y permite añadir/eliminar/imprimir piezas de despiece | Integrante 3 (DEV-1) | **H4 (Sprint 2)** |
| **PT-08** | Construcción | Módulo Despacho, Rastreo Público y Dashboard | Rutas `/despacho`, `/rastreo` y `/` (`DespachoApp`, `RastreoApp`, `DashboardResumen`) | Bloquea entrega con saldo `> 0` (`RN-KOK-05`); rastreo público oculta montos internos | Integrante 4 (DEV-2) | **H4 (Sprint 2)** |
| **PT-09** | Construcción | Módulo Almacén CRUD completo y Control de Retazos | Ruta `/inventario` (`InventarioApp.tsx`) | Crear/editar/eliminar/buscar insumos, alertas stock mínimo y clasificación `> 0.50×0.50m` (`RN-KOK-03`) | Integrante 4 (DEV-2) | **H5 (IOC)** |
| **PT-10** | Construcción | Control de Acceso RBAC por rol y QA de compilación | `permisos.ts`, `BannerRBAC.tsx`, `Navbar.tsx` + build verificado | Los 4 roles ven/bloquean acciones según matriz `RNF-004`; `astro build` con 0 errores | Integrante 1 (PM) | **H5 (IOC)** |
| **PT-11** | Transición | Gobernanza SCM y Auditoría ISO/IEC 29110 | `07_GOBERNANZA_CONFIGURACION_SCM.md` y `08_AUDITORIA_ISO_29110.md` | Evidencias trazadas a commits reales y evaluación completa de procesos `PM` y `SI` | Integrante 4 (QA) | **H6 (PR)** |
| **PT-12** | Transición | Integración de expediente, demo en vivo y sustentación | Carpeta `entregbles/` completa + `09_GUION_EXPOSICION_4_PERSONAS.md` | Repositorio ordenado, demo probada y ensayo cronometrado por los 4 integrantes | Integrante 1 (PM) | **H6 (PR)** |

---

## 3. Hitos Principales del Proyecto

| ID Hito | Nombre del Hito | Semana Objetivo | Paquetes Cerrados | Línea Base |
| :---: | :--- | :---: | :---: | :---: |
| **H1** | Aprobación de Objetivos y Requisitos (LCO) | Semana 1 | `PT-01`, `PT-02` | `LB-01` |
| **H2** | Aprobación de Arquitectura y Planificación (LCA) | Semana 2 | `PT-03`, `PT-04` | `LB-02` |
| **H3** | Entrega Incremental 1: Flujo Comercial (Cotización + Caja) | Semana 3 | `PT-05`, `PT-06` | — |
| **H4** | Entrega Incremental 2: Producción y Logística | Semana 4 (mitad) | `PT-07`, `PT-08` | — |
| **H5** | Capacidad Operativa Inicial — MVP Compilado (IOC) | Semana 4 (fin) | `PT-09`, `PT-10` | `LB-03` |
| **H6** | Cierre, Auditoría ISO 29110 y Sustentación Final (PR) | Semana 5 | `PT-11`, `PT-12` | `LB-04` |
