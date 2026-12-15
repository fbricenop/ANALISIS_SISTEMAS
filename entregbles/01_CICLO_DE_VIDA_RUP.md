# 01. DEFINICIÓN Y JUSTIFICACIÓN DEL CICLO DE VIDA DEL PROYECTO
## Proyecto: KOKI-ERP/MES — Mueblería Koki

**Criterio de Rúbrica cubierto:** **Criterio 6** (*Define y justifica el ciclo de vida del proyecto — Incepción, Elaboración, Construcción y Transición — en función del alcance, complejidad y riesgos*).

---

## 1. Modelo de Ciclo de Vida Seleccionado
Se adopta un **Ciclo de Vida Iterativo e Incremental basado en RUP (Rational Unified Process)** complementado con prácticas ágiles de **Scrum** (*Backlog Refinement* y Sprints cortos de 1 semana) para el desarrollo de **KOKI-ERP/MES**.

```mermaid
flowchart LR
    I["FASE 1: INCEPCIÓN<br/>(Semana 1)<br/>Alcance, SRS, Riesgos<br/>Hito: LCO"] --> E["FASE 2: ELABORACIÓN<br/>(Semana 2)<br/>UML/DFD, Arquitectura, PF/PERT<br/>Hito: LCA"]
    E --> C["FASE 3: CONSTRUCCIÓN<br/>(Semanas 3 y 4)<br/>Sprints MVP koki-erp + RBAC + CRUD<br/>Hito: IOC"]
    C --> T["FASE 4: TRANSICIÓN<br/>(Semana 5)<br/>Auditoría ISO 29110, QA y Entrega<br/>Hito: PR"]
```

---

## 2. Justificación Técnica (Alcance, Complejidad y Riesgos)

¿Por qué **RUP + iteraciones cortas** y no Cascada pura o Scrum sin documentación formal?

1. **Por el Alcance (Proceso Core transversal):**  
   El sistema abarca 8 requisitos funcionales (`RF-001` a `RF-008`) que cruzan 5 áreas operativas (Ventas, Caja, Taller/Corte, Almacén y Despacho) más un portal público para clientes. RUP permite cerrar el límite del sistema desde Incepción evitando *scope creep* (ej. dejando CNC automático y pagos internacionales fuera de alcance).
2. **Por la Complejidad de Reglas de Negocio:**  
   Existen reglas estrictas (`RN-KOK-01` fórmula paramétrica con merma y margen, `RN-KOK-02` bloqueo por anticipo `< 50%`, `RN-KOK-03` clasificación de retazos `> 0.50×0.50 m`, `RN-KOK-04` validación DNI/RUC SUNAT, `RN-KOK-05` bloqueo de entrega con saldo pendiente). Un enfoque puramente informal fallaría al no estabilizar primero el dominio y la arquitectura en **Elaboración**.
3. **Por la Mitigación Temprana de Riesgos:**  
   Un modelo en Cascada postergaría la validación hasta el final, exponiendo el proyecto a fallas críticas (rechazo de la fórmula de cotización, internet inestable en taller o descoordinación de estados). RUP ataca los riesgos arquitectónicos en Elaboración y entrega incrementos funcionales verificables en Construcción.

---

## 3. Detalle de Fases, Entregables e Hitos de Control

| Fase RUP | Objetivo Principal | Actividades Clave | Entregables Verificables | Hito y Criterio de Salida |
| :--- | :--- | :--- | :--- | :--- |
| **1. Incepción** | Comprender el negocio de Mueblería Koki y fijar la visión y alcance. | Entrevistas al dueño y taller (`E-01`), matriz de stakeholders (`ST-001`..`ST-007`), necesidades crudas (`N-001`..`N-008`), catálogo de reglas `RN-KOK` y SRS inicial. | Ficha de alcance, `ESQUEMA_MAESTRO_KOKI.md` (secciones 1–6), `00_INDICE_Y_ACUERDOS.md`. | **LCO (Objetivos del Ciclo de Vida):** Alcance cerrado, 8 RF y 7 RNF aprobados por el equipo. |
| **2. Elaboración** | Estabilizar la arquitectura, el modelado formal y el plan cuantitativo. | Diagramas DFD (0.0, 0, 1) y UML (CU, Secuencia, Actividades, Estados, Clases, Despliegue), Matriz RTM, EDT/WBS, conteo IFPUG (PF), PERT y Matriz de Riesgos. | Carpeta `DIAGRAMAS_DE_CLASE/`, `02_EDT_WBS.md`, `03_ESTIMACION_PUNTOS_FUNCION.md`, `04_ESTIMACION_TRES_PUNTOS_PERT.md`, `05_PLANIFICACION_Y_RIESGOS.md`. | **LCA (Arquitectura del Ciclo de Vida):** Arquitectura estable, trazabilidad 100% en RTM y plan de riesgos/esfuerzo aprobado. |
| **3. Construcción** | Desarrollar incrementalmente los módulos del MVP verificando cada regla de negocio. | Implementación en `koki-erp/` (Astro + React + TS): dominio y motor `RN-KOK-01..05`, Cotizador, Caja 50%, Taller/Despiece, Despacho, Almacén CRUD + Retazos, Rastreo y RBAC (`RNF-004`). | Código fuente en `koki-erp/`, build estático sin errores (`7 páginas`), sesiones de *Backlog Refinement*. | **IOC (Capacidad Operativa Inicial):** MVP compilado y ejecutable de punta a punta con todas las reglas `RN-KOK` activas. |
| **4. Transición** | Validar calidad, auditar procesos y preparar el cierre y sustentación. | Pruebas funcionales del flujo completo, control de configuración (`LB-04`), auditoría frente al perfil básico **ISO/IEC 29110** y preparación del guion de exposición. | `07_GOBERNANZA_CONFIGURACION_SCM.md`, `08_AUDITORIA_ISO_29110.md`, `09_GUION_EXPOSICION_4_PERSONAS.md` y repositorio limpio. | **PR (Lanzamiento del Producto):** Expediente completo subido al repositorio y demo lista para evaluación del jurado. |

---

## 4. Relación entre Fases y Distribución del Esfuerzo

Con base en la estimación PERT (`187.00 horas` esperadas, detalladas en `04_ESTIMACION_TRES_PUNTOS_PERT.md`):

| Fase RUP | Paquetes de Trabajo | Esfuerzo Esperado (E) | % del Proyecto |
| :--- | :---: | :---: | :---: |
| 1. Incepción | `PT-01`, `PT-02` | `26.66 h` | `14.3%` |
| 2. Elaboración | `PT-03`, `PT-04` | `36.66 h` | `19.6%` |
| 3. Construcción | `PT-05` a `PT-10` | `103.00 h` | `55.1%` |
| 4. Transición | `PT-11`, `PT-12` | `20.66 h` | `11.0%` |
| **TOTAL** | **12 paquetes** | **`187.00 h`** | **`100.0%`** |

*(Nota: la proporción 14% / 20% / 55% / 11% se alinea estrechamente con la distribución teórica recomendada por RUP: ~10–15% Incepción, ~20% Elaboración, ~55–60% Construcción y ~10–15% Transición.)*
