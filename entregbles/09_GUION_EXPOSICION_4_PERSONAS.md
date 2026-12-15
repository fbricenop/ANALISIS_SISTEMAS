# 09. GUION DE EXPOSICIÓN FINAL (4 PERSONAS — 16 MINUTOS)
## Proyecto: KOKI-ERP/MES — Mueblería Koki (Tacna, Perú)

**Criterios de Rúbrica cubiertos:** C1–C4 (coherencia, análisis, conclusiones, respuestas) y C14–C20 (dominio técnico, voz, seguridad, tiempo equilibrado, pensamiento crítico, diseño visual y calidad de sustentación).

---

## 1. Distribución Equilibrada del Tiempo y Diapositivas

| Expositor | Bloque Temático | Tiempo | Diapositivas / Recurso Visual | Criterios Clave |
| :--- | :--- | :---: | :--- | :---: |
| **Integrante 1** (PM) | Problema, Alcance, Ciclo de Vida RUP y EDT/WBS | `00:00 – 04:00` (4 min) | Diap. 1–4 (Ficha, Flujo RUP, Diagrama WBS) | C1, C5, C6, C7 |
| **Integrante 2** (BA) | Puntos de Función (IFPUG), PERT, Riesgos y Backlog Refinement | `04:00 – 08:00` (4 min) | Diap. 5–8 (Tablas UFP/VAF, PERT, Matriz Riesgos, Sprints) | C2, C8, C9, C10, C11 |
| **Integrante 3** (DEV-1) | **Demo en vivo del MVP (`koki-erp/`)**: Flujo Core, `RN-KOK`, CRUD y RBAC | `08:00 – 12:00` (4 min) | Navegador en `http://localhost:4321` (sin diapositivas) | C2, C5, C14, C19 |
| **Integrante 4** (QA) | Gobernanza SCM (Git), Auditoría ISO/IEC 29110, Limitaciones y Conclusiones | `12:00 – 16:00` (4 min) | Diap. 9–12 (GitGraph, Tabla ISO 90%, Mejoras, Conclusiones) | C3, C12, C13, C18 |

> **Regla de oro (Criterio 20):** No leer las diapositivas. Las láminas deben llevar solo **diagramas, tablas con cifras clave y palabras guía**; el guion de abajo sirve como estructura hablada natural.

---

## 2. Guion Detallado por Integrante

### INTEGRANTE 1 — Contexto, Ciclo de Vida RUP y EDT/WBS (`00:00 – 04:00`)

- **[00:00 – 01:00 | Diap. 1–2: Problema y Alcance]**
  - *Apertura:* «Buenos días/tardes, señores miembros del jurado. Presentamos el expediente integral y el MVP de **KOKI-ERP/MES**, diseñado para **Mueblería Koki** en Tacna.»
  - *Problema evidenciado (`E-01`):* «En el levantamiento inicial identificamos 8 necesidades críticas: registros manuales en cuadernos, demoras e inconsistencias al cotizar muebles a medida, fichas de corte ambiguas para el carpintero y llamadas constantes de clientes preguntando por su pedido.»
  - *Límites claros:* «Delimitamos 8 Requisitos Funcionales bajo ISO 29148, 7 No Funcionales cuantificados bajo ISO 25010 y 5 Reglas de Negocio independientes (`RN-KOK-01` a `05`), dejando explícitamente fuera de alcance CNC automático y pasarelas internacionales.»

- **[01:00 – 02:30 | Diap. 3: Ciclo de Vida RUP (C6)]**
  - *Justificación:* «Elegimos un **ciclo de vida iterativo e incremental RUP** combinado con Sprints cortos de Scrum —y no Cascada pura— por tres razones: el proceso cruza 5 áreas operativas, existen reglas de negocio estrictas que exigen estabilizar la arquitectura antes de programar, y necesitábamos mitigar riesgos temprano.»
  - *Fases e hitos:* «Estructuramos las 4 fases: **Incepción** (14% del esfuerzo, hito LCO con SRS aprobado), **Elaboración** (20%, hito LCA con UML/DFD, RTM y estimaciones), **Construcción** (55%, hito IOC con el MVP compilado) y **Transición** (11%, hito PR con auditoría ISO 29110 y cierre).»

- **[02:30 – 04:00 | Diap. 4: EDT / WBS (C7)]**
  - *Desglose:* «Nuestra EDT descompone el proyecto en **12 paquetes de trabajo verificables (`PT-01` a `PT-12`)**, cada uno con entregable concreto, criterio de aceptación, hito y un único responsable entre los 4 integrantes.»
  - *Pase a Integrante 2:* «Sobre estos 12 paquetes aplicamos nuestras estimaciones cuantitativas. Le doy el pase a [Nombre Integrante 2].»

---

### INTEGRANTE 2 — Estimaciones (IFPUG + PERT), Riesgos y Backlog (`04:00 – 08:00`)

- **[04:00 – 05:15 | Diap. 5: Puntos de Función IFPUG (C8)]**
  - *Conteo:* «Para estimar el tamaño funcional del subconjunto priorizado (`RF-001` a `RF-008`), aplicamos **Puntos de Función IFPUG**. Identificamos 6 archivos lógicos internos (`ILF = 42`), 1 interfaz externa con SUNAT/OSE (`EIF = 5`), 9 entradas (`EI = 31`), 6 salidas con lógica derivada (`EO = 29`) y 4 consultas (`EQ = 12`), sumando **119 Puntos de Función Sin Ajustar (UFP)**.»
  - *Ajuste:* «Evaluando las 14 características generales del sistema obtuvimos un `TDI = 42`, dando un factor `VAF = 1.07` y **127.33 Puntos de Función Ajustados (AFP)**. Con una productividad de `1.45 h/PF` para nuestro stack web moderno, el esfuerzo estimado es de **184.63 horas-persona**.»

- **[05:15 – 06:20 | Diap. 6: Estimación de Tres Puntos PERT (C9)]**
  - *Resultados:* «En paralelo, estimamos cada uno de los 12 paquetes de la EDT mediante **PERT (Optimista, Más Probable y Pesimista)**. Obtuvimos un tiempo esperado total de **187.00 horas**, con una desviación estándar global de **6.26 horas** —lo que da un intervalo de confianza al 95% entre `174.48` y `199.52 horas`.»
  - *Triangulación:* «Noten que IFPUG (`184.63 h`) y PERT (`187.00 h`) convergen con una diferencia de solo **1.27%**, validando la consistencia de nuestra planificación.»

- **[06:20 – 07:15 | Diap. 7: Riesgos y Ajuste Pesimista (C10)]**
  - *Integración:* «Cuantificamos 6 riesgos críticos mediante valor esperado ($EMV = p \times I$), obteniendo una **reserva de contingencia de 26.50 horas**. Sumada a la línea base PERT, fija nuestro plan aprobado en **213.50 horas (~4.5 semanas)**, cubierto por un cronograma de 5 semanas (240 h de capacidad del equipo).»
  - *Decisión clave:* «El mayor riesgo (`R-02`, caída de BD externa o SUNAT en demo) fue mitigado desacoplando el MVP con `localStorage` y comprobante mock SUNAT.»

- **[07:15 – 08:00 | Diap. 8: Backlog Refinement y Cronograma (C11)]**
  - *Seguimiento:* «Ordenamos el trabajo en 8 historias *Must/Should* y ejecutamos **2 sesiones formales de Backlog Refinement**: en la primera descompusimos Caja (`HU-02`) separando el OSE real a v2; en la segunda elevamos el **RBAC real (`HU-07`)** y el **CRUD completo de almacén (`HU-06`)** a prioridad *Must*.»
  - *Pase a Integrante 3:* «Ahora [Nombre Integrante 3] demostrará estas reglas funcionando en vivo en nuestro MVP.»

---

### INTEGRANTE 3 — Demo en Vivo del MVP `koki-erp/` (`08:00 – 12:00`)

*(Preparación previa: tener `http://localhost:4321` abierto en Chrome y haber presionado "Demo" antes de empezar para partir con datos limpios.)*

- **[08:00 – 09:00 | Inicio + `/cotizador` (`RF-001`, `RN-KOK-01`)]**
  - Mostrar los 4 KPIs del Dashboard (`RF-008`) y entrar a **`/cotizador`**.
  - Cambiar planchas/merma/margen y mostrar el cálculo instantáneo de `RN-KOK-01` + el anticipo mínimo del 50%. Guardar una cotización rápida (ej. *Cliente: Ana Torres, DNI: 71234567*).

- **[09:00 – 10:00 | `/caja` (`RF-002`, `RN-KOK-02`, `RN-KOK-04`)]**
  - Seleccionar la cotización recién creada.
  - **Prueba negativa en vivo (impresiona al jurado):** poner un anticipo menor al 50% (ej. `S/ 100`) y presionar el botón → **el sistema bloquea la operación citando `RN-KOK-02`**.
  - Corregir al 50%, elegir Boleta/Yape y crear el pedido → mostrar que genera `PED-...`, `OT-...`, comprobante mock y código de rastreo `KOKI-XXXX`.

- **[10:00 – 11:00 | `/taller` (`RF-003`/`004`) + `/despacho` (`RF-005`, `RN-KOK-05`)]**
  - En **`/taller`**, avanzar el pedido en el Kanban hasta `Listo para Despacho` y mostrar la **Ficha Técnica de Despiece** editable e imprimible.
  - En **`/despacho`**, marcar *Salir a ruta* e intentar *Confirmar entrega* con saldo pendiente → **el sistema bloquea citando `RN-KOK-05`**. Luego pulsar *Cobrar saldo* y confirmar la entrega exitosamente.

- **[11:00 – 12:00 | `/inventario` (CRUD + `RN-KOK-03`) + RBAC (`RNF-004`) + `/rastreo` (`RF-006`)]**
  - En **`/inventario`**, mostrar alertas de stock mínimo, crear/editar un insumo rápido y registrar un retazo (`0.80 × 0.60 m` → `RETAZO_REAPROVECHABLE`).
  - **Demostración de RBAC (`RNF-004`):** cambiar el selector superior de `Admin` a `Transportista` → mostrar los **candados en el Navbar** y el banner de modo solo lectura en `/inventario`.
  - Cerrar en **`/rastreo`** consultando `KOKI-2026` (vista pública sin datos financieros).
  - *Pase a Integrante 4:* «Con el MVP validado, [Nombre Integrante 4] presentará nuestra gobernanza de configuración, auditoría ISO 29110 y conclusiones.»

---

### INTEGRANTE 4 — Gobernanza SCM, Auditoría ISO/IEC 29110 y Conclusiones (`12:00 – 16:00`)

- **[12:00 – 13:15 | Diap. 9: Gobernanza de Configuración SCM (C12)]**
  - «Todo el proyecto está versionado en `fbricenop/ANALISIS_SISTEMAS`. Definimos los elementos de configuración controlados (`ESQUEMAS/`, `DIAGRAMAS_DE_CLASE/`, `koki-erp/src/`, `entregbles/`) y aislamos referencias externas y `node_modules` mediante `.gitignore`.»
  - «Establecimos **4 Líneas Base trazables a commits reales**: `LB-01` Requisitos (`efe0736`), `LB-02` Diagramas UML (`2cae5a9`), `LB-03` MVP con RBAC y CRUD (`4ca9cd4`) y `LB-04` Expediente Final (`v1.0.0`), junto con política de ramas `feat/*` y *Conventional Commits*.»

- **[13:15 – 14:45 | Diap. 10–11: Auditoría ISO/IEC 29110 y Pensamiento Crítico (C13, C18)]**
  - «Auditamos nuestro propio proceso frente al **Perfil Básico de ISO/IEC 29110**, ideal para equipos pequeños de 4 personas. Obtuvimos **87.5% en Gestión de Proyectos (`PM`: 7/8)** y **91.7% en Implementación de Software (`SI`: 11/12)**, logrando un **90.0% global**.»
  - *Autocrítica con evidencia (Criterio 18):* «Con honestidad técnica, detectamos dos brechas reales: en `PM.3`, algunos commits iniciales se hicieron directo en `main` con mensajes informales (`funciona!`, `huh`); y en `SI.5`, aún debemos automatizar las pruebas unitarias para alcanzar el 70% de cobertura del `RNF-007`. Ambas tienen acciones correctivas concretas en nuestro plan de mejora (`MC-01` a `MC-03`).»

- **[14:45 – 16:00 | Diap. 12: Conclusiones (C3)]**
  - «En conclusión:
    1. **Alineación a objetivos:** logramos trazabilidad completa desde la entrevista en Mueblería Koki hasta un MVP ejecutable que hace cumplir las 5 reglas de negocio críticas (`RN-KOK-01`..`05`).
    2. **Rigor de planificación:** la convergencia entre IFPUG (`184.63 h`) y PERT (`187.00 h`), integrada con nuestra reserva de riesgos (`+26.50 h`), demuestra control cuantitativo real del proyecto.
    3. **Escalabilidad:** aunque el MVP usa `localStorage` para garantizar resiliencia en validación, la separación de capas permite migrar `store.ts` a PostgreSQL y OSE SUNAT sin reescribir la lógica de negocio ni las interfaces.»
  - *Cierre:* «Muchas gracias por su atención. Quedamos atentos a sus preguntas.»

---

## 3. Banco de Preguntas Probables del Jurado (Criterios 4, 16 y 18)

1. **¿Por qué usaron `localStorage` en el MVP si su diagrama de despliegue especifica PostgreSQL 16?**  
   *Respuesta:* Fue una decisión deliberada de mitigación del riesgo `R-02` (caída de red/credenciales en demo). Como la lógica de negocio (`reglasNegocio.ts`, `permisos.ts`) está desacoplada de la capa de persistencia (`store.ts`), migrar a PostgreSQL/API REST en v2 solo requiere sustituir `store.ts` sin tocar las reglas ni la UI.
2. **¿Cómo justifican su tasa de productividad de `1.45 h/PF` en Puntos de Función?**  
   *Respuesta:* Considera que el MVP usa un stack moderno de alta productividad (Astro + React + Tailwind + TypeScript) sin costo de infraestructura/DevOps en esta fase y reutilizando componentes; además, se trianguló contra la estimación PERT independiente (`187 h`), dando una diferencia de solo `1.27%`.
3. **¿Qué pasa si ocurren simultáneamente sus riesgos más graves?**  
   *Respuesta:* En nuestro escenario pesimista ajustado (`05_PLANIFICACION_Y_RIESGOS.md`), si se materializan los 3 mayores riesgos (`R-02`, `R-01`, `R-06` = `+40 h`), el esfuerzo sube a `227 h`, aún absorbible dentro de las 5 semanas (`240 h` de capacidad del equipo) gracias al buffer planificado.
4. **¿Por qué no incluyeron integración real con SUNAT en el MVP?**  
   *Respuesta:* Porque emitir comprobantes reales exige certificado digital tributario y credenciales SOL/OSE de la empresa; en el MVP implementamos la validación estricta de `RN-KOK-04` (DNI 8 / RUC 11 según Boleta/Factura) y el contrato de respuesta CDR simulado listo para conectar un OSE en producción.
5. **¿Qué diferencia hay entre un Requisito Funcional y una Regla de Negocio en su sistema?**  
   *Respuesta:* El `RF` define *qué hace el software* (ej. `RF-002` registrar anticipo), mientras que la `RN` es la *política organizacional* que restringe esa acción (`RN-KOK-02`: no iniciar fabricación si el anticipo es menor al 50%). Por eso las implementamos en un módulo puro independiente (`reglasNegocio.ts`).
6. **En su auditoría ISO 29110 sacaron 90%, ¿por qué no 100%?**  
   *Respuesta:* Porque auditamos evidencias reales del repositorio, no ideales en papel. Identificamos 2 brechas reales (`PM.3` por commits iniciales directos a `main` y `SI.5` por falta de tests unitarios automatizados) y definimos el plan correctivo `MC-01`..`MC-03` para cerrarlas.
