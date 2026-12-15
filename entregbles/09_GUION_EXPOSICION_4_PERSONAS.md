# 09. GUION MEJORADO DE EXPOSICIÓN FINAL (4 PERSONAS — 16 MINUTOS)
## Proyecto: Sistema Web de Gestión para Mueblería Koki (`KOKI-ERP/MES`)
**Base documental oficial:** `entregbles/SALIDA_INFORME/INFORME_FINAL_UNIFICADO_KOKI.pdf` (48 páginas) + `EXPOSICION_FINAL_KOKI.pptx` (14 diapositivas) + MVP `koki-erp/`.

---

## 1. Hilo Conductor y Distribución Equilibrada (4 Personas × 4 Minutos)

El guion recorre **todo el proceso de ingeniería de principio a fin** —desde el diagnóstico manual en Mueblería Koki hasta la solución web ejecutable—, poniendo foco explícito en **cada entregable verificable de la rúbrica (C1–C20)** y en **la solución construida (`koki-erp/`)**.

| Expositor | Bloque del Proceso y Entregables que Sustenta | Tiempo | Diapositivas | Criterios Rúbrica |
| :--- | :--- | :---: | :---: | :---: |
| **Integrante 1** (PM / Líder) | **1. Origen y Gobierno:** Problema en Mueblería Koki, Acuerdos del Equipo, Ciclo de Vida Híbrido (**RUP + Scrum**), Elicitación (`ST`, `N`, `RU`, `RN`), SRS (**ISO 29148 / ISO 25010**) y Modelado (**DFD + UML 2.5.1**). | `00:00 – 04:00` (4 min) | Diap. 1–5 | C1, C5, C6, C14 |
| **Integrante 2** (BA / Planificación) | **2. Planificación Cuantitativa y Riesgos:** Backlog INVEST, **BDD Gherkin**, **Backlog Refinement** (DoR/DoD), **WBS 100%**, **IFPUG (`84 UFP`)**, **PERT / Monte Carlo (`P50 = 672 h`, `P80 = 810 h` / `S/ 32,400`)** y **Riesgos ISO 16085 (`12 riesgos` + Matriz de Conciliación)**. | `04:00 – 08:00` (4 min) | Diap. 6–9 | C2, C7, C8, C9, C10, C11 |
| **Integrante 3** (DEV-1 / Solución) | **3. La Solución Implementada y Demo en Vivo (`koki-erp/`):** Arquitectura del MVP (Astro + React + TS + `localStorage`) y recorrido en vivo resolviendo cada dolor del taller: **Cotizador → Caja 50% → Taller/Despiece → Despacho → Almacén CRUD/Retazos → RBAC real → Rastreo Cliente**. | `08:00 – 12:00` (4 min) | Diap. 10–11 + Navegador en vivo | C2, C5, C14, C19 |
| **Integrante 4** (QA / Auditor) | **4. Calidad, Gobernanza y Cierre:** **RTM de 18 eslabones**, **Bitácora SQA (`OBS-01`..`08`)**, **Gobernanza SCM** (commits reales `LB-01`..`LB-04`), **Auditoría ISO/IEC 29110 (`90%`)** con autocrítica y plan de mejora (`MC-01`..`03`), y **Conclusiones**. | `12:00 – 16:00` (4 min) | Diap. 12–14 | C3, C12, C13, C18, C20 |

> **Recomendación de oro (C15, C17, C20):** No leer las diapositivas. Cada expositor mira al jurado, usa las tablas/diagramas solo como apoyo visual y cierra dando un pase limpio al siguiente compañero.

---

## 2. Guion Hablado Detallado por Integrante

### INTEGRANTE 1 — Diagnóstico, Ciclo de Vida, Requisitos y Modelado (`00:00 – 04:00`)

- **[00:00 – 00:50 | Diap. 1–2: Problema Real y Acuerdos del Equipo (C1, C5)]**
  - «Buenos días/tardes, señores miembros del jurado. Presentamos el proceso completo de ingeniería y la solución web para **Mueblería Koki**, empresa de muebles de melamina a medida en Tacna.»
  - «¿De dónde partimos? En nuestras entrevistas y observación directa en tienda y taller (`E-01`) detectamos cuatro cuellos de botella críticos: apuntes en cuadernos de papel que se pierden, demoras e inconsistencias al cotizar, bosquejos ambiguos que generan errores de corte en carpintería y llamadas constantes de clientes preguntando por su mueble.»
  - «Para abordarlo, nuestro equipo de 4 integrantes formalizó acuerdos de trabajo, convenciones técnicas y roles claros: gestión/SCM, análisis de negocio, desarrollo core y QA/auditoría.»

- **[00:50 – 01:55 | Diap. 3: Ciclo de Vida Híbrido RUP + Scrum (C6)]**
  - «Definimos un **ciclo de vida híbrido RUP + Scrum** en 4 semanas (28 días, 4 Sprints de 1 semana). ¿Por qué esta combinación y no Cascada pura? Porque **RUP** nos da el gobierno formal de arquitectura, requisitos SRS, diagramas UML y líneas base a lo largo de sus 4 fases (*Inicio, Elaboración, Construcción y Transición*), mientras **Scrum** nos permite entregar incrementos inspeccionables cada semana y mitigar riesgos temprano.»

- **[01:55 – 03:00 | Diap. 4: Elicitación, SRS ISO 29148 y Calidad ISO 25010]**
  - «En la fase de análisis transformamos la realidad del negocio en entregables formales: identificamos **7 stakeholders (`ST-001` a `ST-007`)**, **7 necesidades crudas (`N-001` a `N-007`)**, **7 requisitos de usuario (`RU-01` a `RU-07`)** y **8 reglas de negocio independientes (`RN-01` a `RN-08`)** —como la obligatoriedad de imagen referencial, el semáforo dinámico de inventario y el flujo lineal de taller.»
  - «Con ello especificamos **7 Requisitos Funcionales** bajo la sintaxis normativa **ISO/IEC/IEEE 29148** y **4 Requisitos No Funcionales** medibles bajo **ISO/IEC 25010:2023**, exigiendo tiempos de respuesta $\le 1.5\text{ s}$ ante 300 usuarios concurrentes y control de acceso por roles.»

- **[03:00 – 04:00 | Diap. 5: Modelado Multiparadigma DFD + UML 2.5.1]**
  - «Antes de escribir una sola línea de código, validamos el diseño desde dos perspectivas complementarias: el **modelado estructurado DFD** (Contexto `0.0`, Nivel `0` con 6 procesos y 5 almacenes, y Nivel `1` del proceso crítico de conversión a pedido cumpliendo la *Regla de Balanceo*) y el **modelado orientado a objetos OMG UML 2.5.1** (Diagramas de Clases, Despliegue, Paquetes, y Casos de Uso, Actividades y Secuencia para cada uno de los 7 RF, todos incluidos en las 48 páginas de nuestro informe).»
  - *Pase:* «Con el diseño estabilizado, pasamos a la planificación cuantitativa, estimaciones y gestión de riesgos con [Nombre Integrante 2].»

---

### INTEGRANTE 2 — Agile/BDD, WBS, IFPUG, PERT/Monte Carlo y Riesgos (`04:00 – 08:00`)

- **[04:00 – 05:00 | Diap. 6: Agile INVEST, BDD Gherkin y Backlog Refinement (C11)]**
  - «Para llevar los requisitos a construcción, formulamos un **Product Backlog de 7 Historias de Usuario (`HU-01` a `HU-07`)** evaluadas con criterios **INVEST** (34 Story Points) y especificaciones ejecutables en **BDD Gherkin** (*Given-When-Then* y *Scenario Outline* para bloquear conversiones inválidas).»
  - «Además, evidenciamos **2 sesiones formales de Backlog Refinement** con puertas **DoR y DoD**: en el primer refinement separamos la integración real con SUNAT a v2 y adoptamos persistencia local para eliminar fallos de red en demo; en el segundo elevamos el **control de acceso RBAC real** y el **CRUD completo de inventario** a prioridad *Must*.»

- **[05:00 – 06:00 | Diap. 7: Línea Base WBS 100% y Puntos de Función IFPUG (C7, C8)]**
  - «Descompusimos el alcance al 100% en nuestra **EDT/WBS** en 7 módulos (`1.1` a `1.7`) con paquetes de trabajo verificables, responsables e hitos.»
  - «Sobre ese alcance aplicamos **Puntos de Función IFPUG**: contabilizamos **6 Entradas Externas (`EI`)**, **2 Salidas Externas (`EO`)**, **2 Consultas (`EQ`)**, **5 Archivos Lógicos Internos (`ILF`)** y **1 Interfaz Externa (`EIF`)**, obteniendo un tamaño funcional total de **84 UFP**.»

- **[06:00 – 07:00 | Diap. 8: Estimación PERT, Simulación Monte Carlo y Presupuesto (C9)]**
  - «Aplicando una productividad de `8 horas-persona/UFP`, obtuvimos un esfuerzo base nominal **P50 de 672 horas-persona (`S/ 26,880`)**. Para incorporar incertidumbre, formulamos la estimación de tres puntos **PERT**: Optimista `571 h`, Más Probable `672 h` y Pesimista `907 h`, con media PERT de **`694.3 horas`**.»
  - «Mediante simulación **Monte Carlo**, fijamos nuestro compromiso seguro al percentil **P80 en 810 horas-persona**, equivalente a un presupuesto defendible de **`S/ 32,400.00`** a tarifa de `S/ 40/hora`.»

- **[07:00 – 08:00 | Diap. 9: Gestión de Riesgos ISO 16085 y Matriz de Conciliación (C10)]**
  - «Bajo **ISO/IEC/IEEE 16085:2021**, registramos **12 riesgos** (4 técnicos, 4 de gestión y 4 externos) en una matriz `5×5`, declarando un umbral obligatorio de tratamiento para toda exposición **$ER \ge 12$** (como fallos en carga de imágenes móvil `RT-01`, *scope creep* por SUNAT `RG-03` e internet inestable en taller `RE-01`).»
  - «Crucialmente, aplicamos la **Matriz de Conciliación para evitar doble contabilización**: `672 h` de esfuerzo base P50 + `54 h` de mitigaciones proactivas + `84 h` de reserva probabilística P80 = exactamente **`810 horas`**.»
  - *Pase:* «Ahora [Nombre Integrante 3] presentará **la solución materializada en software** y la demostrará en vivo.»

---

### INTEGRANTE 3 — La Solución Implementada y Demo en Vivo (`08:00 – 12:00`)

- **[08:00 – 08:45 | Diap. 10: Arquitectura de la Solución (`koki-erp/`)]**
  - «Todo este proceso de análisis y planificación se materializa en nuestra solución: el MVP web **`koki-erp/`**, desarrollado con **Astro 7, React 19, Tailwind CSS v4 y TypeScript estricto**.»
  - «Siguiendo nuestra arquitectura en 3 capas, separamos el **motor puro de reglas de negocio (`reglasNegocio.ts`)** y la **matriz RBAC (`permisos.ts`)** de la capa de persistencia (`store.ts`). Para la fase MVP usamos `localStorage` con datos semilla realistas —mitigando el riesgo de conectividad en taller y en esta exposición— y dejando la arquitectura lista para migrar a PostgreSQL sin tocar la lógica ni las vistas.»

- **[08:45 – 12:00 | Diap. 11 + Demo en Vivo en `http://localhost:4321`]**
  *(Antes de exponer, pulsar el botón `Demo` en la barra superior para partir con datos limpios.)*
  1. **Dashboard KPIs (`/`):** «Al ingresar, el dueño ve en tiempo real ingresos cobrados, cuentas por cobrar, pedidos en proceso y alertas de stock crítico —eliminando el cuaderno físico.»
  2. **Cotizador Paramétrico (`/cotizador`):** «El vendedor ingresa dimensiones, planchas, `% merma`, herrajes, mano de obra y `% margen`; el sistema calcula en tiempo real el precio de venta y el anticipo mínimo del 50%.» *(Guardar 1 cotización rápida).*
  3. **Ventas y Caja (`/caja`):** «Aquí demostramos la regla de negocio en vivo: si intento cobrar un anticipo menor al 50% (`S/ 100`), **el sistema lo bloquea** indicando la regla de negocio. Al ingresar el 50% y un DNI válido, emite el comprobante mock, descuenta planchas del almacén y genera automáticamente el pedido, la Orden de Trabajo y el código público de rastreo.»
  4. **Taller y Despiece (`/taller`) + Despacho (`/despacho`):** «El carpintero avanza el pedido en el tablero de estados y gestiona la **Ficha Técnica de Despiece** editable e imprimible. Al llegar a **Despacho**, si el transportista intenta marcar *Entregado* con saldo pendiente, el sistema lo bloquea hasta liquidar el saldo contra entrega.»
  5. **Almacén CRUD + Retazos (`/inventario`) + RBAC + Rastreo (`/rastreo`):** «En Almacén contamos con **CRUD completo** (crear, editar, eliminar, buscar y filtrar insumos), alertas de stock crítico y clasificación automática de retazos (`> 0.50×0.50m`). Si cambio el perfil superior de `Admin` a `Transportista`, ven cómo aparecen los **candados de seguridad RBAC** y los botones se bloquean en modo solo lectura. Finalmente, en **`/rastreo`**, el cliente consulta `KOKI-2026` y ve su avance sin exponer montos internos.»
  - *Pase:* «Con la solución validada en vivo, [Nombre Integrante 4] cerrará con nuestra trazabilidad SQA, gobernanza SCM, auditoría ISO 29110 y conclusiones.»

---

### INTEGRANTE 4 — SQA, Gobernanza SCM, Auditoría ISO 29110 y Conclusiones (`12:00 – 16:00`)

- **[12:00 – 13:00 | Diap. 12: Trazabilidad RTM 18 Eslabones y Bitácora SQA]**
  - «Para garantizar que nada de lo analizado se perdió al llegar al software, construimos la **Matriz Maestra de Trazabilidad de 18 eslabones**, conectando cada necesidad cruda (`N-001`..`007`) hasta el código, caso de prueba y acta de aceptación con **100% de cobertura**.»
  - «Durante nuestra inspección estática SQA levantamos **8 hallazgos reales (`OBS-01` a `OBS-08`)** —como eliminar *Gold Plating* de WhatsApp no solicitado, corregir tipos de datos `String` a `Decimal` y eliminar el doble conteo en riesgos—, cerrando los 8 al 100% para obtener el dictamen **Quality Gate Sign-Off Aprobado**.»

- **[13:00 – 14:00 | Diap. 13: Gobernanza de Configuración SCM (C12)]**
  - «Todo el proyecto está controlado en GitHub (`fbricenop/ANALISIS_SISTEMAS`) con `.gitignore` para aislar `node_modules` y repositorios de referencia. Establecimos política de ramas (`feat/*`, `fix/*`, `docs/*`), *Conventional Commits*, SemVer y **4 Líneas Base trazables a commits reales**: `LB-01` Requisitos (`efe0736`), `LB-02` Diagramas UML (`2cae5a9`), `LB-03` MVP con RBAC y CRUD (`4ca9cd4`) y `LB-04` Informe Final Consolidado (`7c9fd4b`).»

- **[14:00 – 15:00 | Diap. 13: Auditoría ISO/IEC 29110 y Pensamiento Crítico (C13, C18)]**
  - «Auditamos nuestro proceso de 4 personas frente al **Perfil Básico ISO/IEC 29110**, obteniendo **87.5% en Gestión de Proyectos (`PM`: 7/8)** y **91.7% en Implementación (`SI`: 11/12)**, para un **90.0% global**.»
  - «Con autocrítica basada en evidencia real del repositorio, reconocemos dos brechas concretas: en `PM.3`, algunos commits tempranos se hicieron directo a `main` con mensajes informales; y en `SI.5`, aún debemos automatizar las pruebas unitarias para garantizar $\ge 70\%$ de cobertura. Ambas están cubiertas en nuestro plan de mejora continua (`MC-01` a `MC-03`).»

- **[15:00 – 16:00 | Diap. 14: Conclusiones Finales (C3)]**
  - «Para cerrar, tres conclusiones clave:
    1. **Proceso completo y trazable:** recorrimos desde la entrevista en Mueblería Koki hasta un MVP funcional verificado, cerrando el 100% de la trazabilidad y los hallazgos SQA.
    2. **Planificación defendible:** la integración de IFPUG (`84 UFP`), PERT/Monte Carlo (`P80 = 810 h` / `S/ 32,400`) y Riesgos ISO 16085 sin doble contabilización respalda la viabilidad técnica y económica.
    3. **Solución real y escalable:** `koki-erp/` resuelve hoy los problemas operativos del taller con RBAC y CRUD completo, y su arquitectura en capas permite escalar a PostgreSQL y facturación SUNAT real en la siguiente fase.»
  - «Muchas gracias por su atención. Quedamos atentos a sus preguntas.»

---

## 3. Banco de Preguntas del Jurado y Respuestas Técnicas (C4, C16, C18)

1. **¿Cómo evitaron la doble contabilización entre el esfuerzo base y los riesgos?**  
   *Respuesta:* Aplicamos la **Matriz de Conciliación** (Sec. 8.4 del informe): partimos del esfuerzo base P50 (`672 h`), sumamos aparte solo las mitigaciones proactivas de riesgos con $ER \ge 12$ (`+54 h`) que no estaban en la WBS, y añadimos la reserva probabilística Monte Carlo (`+84 h`) hasta llegar exactamente al compromiso P80 (`810 h`).
2. **¿Por qué el informe menciona PostgreSQL/Supabase en el despliegue y el MVP corre con `localStorage`?**  
   *Respuesta:* Fue una decisión deliberada del *Backlog Refinement #1* para mitigar el riesgo `RE-01` (señal inestable de internet en taller y en la demo). Como `store.ts` está desacoplado de `reglasNegocio.ts` y de la UI, migrar a PostgreSQL/Supabase en producción solo requiere cambiar la capa de persistencia sin tocar la lógica ni las pantallas.
3. **¿Cuál fue el hallazgo SQA más importante que corrigieron?**  
   *Respuesta:* `OBS-01` (el DFD Nivel 1 permitía crear orden de taller sin validar que la solicitud estuviera `COTIZADA`), `OBS-02` (eliminamos notificaciones WhatsApp no pedidas por ser *Gold Plating*) y `OBS-07` (reemplazamos un 20% arbitrario de contingencia por la Matriz de Conciliación P50/P80).
4. **¿Por qué en ISO/IEC 29110 se calificaron con 90% y no 100%?**  
   *Respuesta:* Porque auditamos evidencias reales del repositorio Git y no un escenario ideal: detectamos commits iniciales directos en `main` (`PM.3`) y la falta de tests unitarios automatizados (`SI.5`), definiendo las acciones correctivas `MC-01` a `MC-03`.
5. **¿Qué garantiza que un usuario no autorizado no altere precios o stock en su solución?**  
   *Respuesta:* La matriz declarativa de **Control de Acceso Basado en Roles (`src/domain/permisos.ts`)**, que restringe cada acción según el perfil (`Admin`, `Vendedor/Caja`, `Carpintero`, `Transportista`), muestra candados en la navegación y bloquea los botones en modo solo lectura.
