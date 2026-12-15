# 09. GUION DE EXPOSICIÓN FINAL (4 PERSONAS — 16 MINUTOS)
## Proyecto: Sistema Web de Gestión para Mueblería Koki (`KOKI-ERP/MES`)
**Alineado exactamente a:** `EXPOSICION_FINAL_KOKI_v2.pptx` (**13 diapositivas**, sin DFD, sin Sprints y sin lámina SCM/ISO 29110) + `INFORME_FINAL_UNIFICADO_KOKI.pdf` + MVP `koki-erp/`.

---

## 1. Distribución Equilibrada (4 Personas × 4 Minutos)

| Expositor | Bloque del Proceso y Entregables | Tiempo | Diapositivas | Términos Técnicos que Define en Vivo |
| :--- | :--- | :---: | :---: | :--- |
| **Integrante 1** (PM) | Problema, Acuerdos, Ciclo de Vida **RUP**, Elicitación (`ST`, `N`, `RU`, `RN`, `RF`, `RNF`) y Modelado **UML 2.5.1** | `00:00 – 04:00` (4 min) | Diap. 1–5 | *Elicitación, Stakeholder, SRS (ISO 29148), RN vs. RF vs. RNF (ISO 25010), RUP (LCO/LCA/IOC/PR), Composición fuerte, UML 2.5.1* |
| **Integrante 2** (BA) | **INVEST**, **BDD Gherkin**, **Backlog Refinement** (`DoR/DoD`), **WBS 100%**, **IFPUG (`84 UFP`)**, **PERT / Monte Carlo (`P50/P80`)** y **Riesgos ISO 16085** | `04:00 – 08:00` (4 min) | Diap. 6–9 | *INVEST, Living Requirements (BDD), DoR/DoD, WBS 100%, UFP (EI/EO/EQ/ILF/EIF), PERT, Monte Carlo (P50/P80), ER = P×I, Scope Creep, Matriz de Conciliación* |
| **Integrante 3** (DEV-1) | **La Solución (`koki-erp/`)**: Arquitectura en 3 capas, motor de reglas, **CRUD**, **RBAC** y **Demo en vivo** | `08:00 – 12:00` (4 min) | Diap. 10–11 + Navegador | *MVP, Arquitectura en Capas (Desacople), Persistencia local (`localStorage`), CRUD, RBAC (Control de Acceso Basado en Roles)* |
| **Integrante 4** (QA) | **Trazabilidad RTM**, **Auditoría SQA** (`OBS-01..08`), **Quality Gate Sign-Off** y **Conclusiones** | `12:00 – 16:00` (4 min) | Diap. 12–13 | *RTM (Trazabilidad Bidireccional), SQA, Verificación vs. Validación (V&V), Gold Plating, Volatilidad de Requisitos, Quality Gate Sign-Off* |

---

## 2. Guion Hablado Detallado (con Definición Natural de Términos Técnicos)

### INTEGRANTE 1 — Diagnóstico, RUP, Requisitos y Modelado UML (`00:00 – 04:00`)

- **[00:00 – 00:50 | Diap. 1–2: Problema, Alcance y Acuerdos del Equipo]**
  - «Buenos días/tardes, señores miembros del jurado. Presentamos el proceso de análisis de sistemas y la solución web **KOKI-ERP/MES** para **Mueblería Koki** (Tacna).»
  - «Partimos de la **elicitación** —es decir, el descubrimiento estructurado de necesidades reales mediante entrevistas y observación directa en campo (`E-01`)— donde detectamos cuatro dolores críticos: cuadernos de papel propensos a pérdidas, cotizaciones lentas por WhatsApp, bosquejos ambiguos en taller y llamadas constantes de clientes.»
  - «Nuestro equipo de 4 personas definió acuerdos formales y delimitó claramente el **alcance del sistema**: qué entra en el MVP y qué queda fuera (GPS satelital, SUNAT en vivo, app nativa y CNC automático).»

- **[00:50 – 01:55 | Diap. 3: Ciclo de Vida del Proyecto — RUP]**
  - «Adoptamos un **Ciclo de Vida Iterativo e Incremental basado en RUP (Rational Unified Process)** en cuatro fases formales: **Inicio** (hito *LCO*, Objetivos del Ciclo de Vida), **Elaboración** (hito *LCA*, Arquitectura del Ciclo de Vida), **Construcción** (hito *IOC*, Capacidad Operativa Inicial) y **Transición** (hito *PR*, Lanzamiento del Producto).»
  - «¿Por qué RUP y no Cascada pura? Porque RUP permite estabilizar la arquitectura y las reglas de negocio antes de programar, mitigando riesgos de forma temprana en cada iteración.»

- **[01:55 – 03:00 | Diap. 4: Elicitación, SRS ISO 29148 y Calidad ISO 25010]**
  - «Transformamos el lenguaje informal del negocio en una **SRS (Especificación de Requisitos de Software)** auditable. Primero identificamos a los **7 stakeholders** —toda persona o rol que interactúa o influye en el sistema (`ST-001` a `ST-007`)— y sus **7 necesidades crudas** (`N-001` a `N-007`).»
  - «Aquí aplicamos una distinción fundamental de nuestra disciplina:
    - Un **Requisito Funcional (`RF`)**, redactado bajo **ISO/IEC/IEEE 29148**, define *qué debe hacer el software* (`RF-01` a `RF-07`).
    - Una **Regla de Negocio (`RN`)** es la *política organizacional* que restringe esa operación —por ejemplo, `RN-01` exige foto referencial obligatoria y `RN-04` define el semáforo dinámico de stock (`ROJO ≤ mínimo`, `AMARILLO ≤ 1.5×mínimo`).
    - Un **Requisito No Funcional (`RNF`)**, cuantificado bajo **ISO/IEC 25010:2023**, mide *qué tan bien opera el sistema*: exigimos respuesta $\le 1.5\text{ s}$ ante 300 usuarios concurrentes (`RNF-01`), seguridad basada en roles (`RNF-02`) e interfaz responsive (`RNF-03`).»

- **[03:00 – 04:00 | Diap. 5: Modelado Orientado a Objetos — OMG UML 2.5.1]**
  - «Antes de codificar, modelamos el sistema con **OMG UML 2.5.1** en dos vistas:
    - **Vista Estructural:** el *Diagrama de Clases de Dominio* (definiendo atributos privados, tipos `Decimal` para montos y **composiciones fuertes**, es decir, relaciones donde un `Pedido` no puede existir sin su `SolicitudCotizacion` ni una `OrdenProduccion` sin su `Pedido`), el *Diagrama de Despliegue* y el *Diagrama de Paquetes* en 3 capas.
    - **Vista de Comportamiento:** *Diagramas de Casos de Uso (`UCD`)*, *Actividades* y *Secuencia* para cada `RF-01` a `RF-07`, detallando las interacciones síncronas entre interfaz, servicio y persistencia.»
  - *Pase:* «Con la arquitectura modelada, [Nombre Integrante 2] presentará la planificación cuantitativa, estimaciones y gestión de riesgos.»

---

### INTEGRANTE 2 — INVEST/BDD, WBS, IFPUG, PERT/Monte Carlo y Riesgos (`04:00 – 08:00`)

- **[04:00 – 05:00 | Diap. 6: Historias INVEST, BDD Gherkin y Backlog Refinement]**
  - «Tradujimos los requisitos en **7 Historias de Usuario (`HU-01` a `HU-07`, 34 Story Points)** evaluadas bajo el criterio **INVEST** (*Independientes, Negociables, Valiosas, Estimables, Pequeñas y Probables*).»
  - «Para eliminar ambigüedades, aplicamos **BDD (Desarrollo Orientado a Comportamiento)** con sintaxis **Gherkin** (*Given-When-Then*), convirtiendo requisitos estáticos en **Living Requirements** (requisitos vivos verificables), incluyendo un *Scenario Outline* que valida el rechazo de solicitudes no cotizadas.»
  - «Además, ejecutamos **2 sesiones de Backlog Refinement** gobernadas por dos puertas de calidad: **DoR (Definition of Ready)** —que garantiza que ninguna historia entre a desarrollo sin criterios claros— y **DoD (Definition of Done)** —que exige build limpio y validación QA. En el Refinement #1 desacoplamos la persistencia con `localStorage` para mitigar fallos de red; en el #2 elevamos el **RBAC real** y el **CRUD completo** a prioridad *Must*.»

- **[05:00 – 06:00 | Diap. 7: WBS 100% y Puntos de Función IFPUG]**
  - «Construimos la **WBS o EDT (Estructura de Desglose del Trabajo)** bajo la **Regla del 100%**, asegurando que el árbol de 7 módulos (`1.1` a `1.7`) incluya todo el trabajo necesario y nada fuera de alcance.»
  - «Para medir el tamaño funcional de forma objetiva e independiente del lenguaje de programación, aplicamos **Puntos de Función IFPUG**, clasificando cada transacción en:
    - **EI (Entradas Externas):** procesos que ingresan y modifican datos (6 transacciones = `25 UFP`).
    - **EO (Salidas Externas):** reportes o cálculos derivados (2 transacciones = `12 UFP`).
    - **EQ (Consultas Externas):** búsquedas sin cálculo derivado complejo (2 transacciones = `7 UFP`).
    - **ILF (Archivos Lógicos Internos):** datos mantenidos dentro del sistema (5 archivos = `35 UFP`).
    - **EIF (Archivo de Interfaz Externa):** servicio de almacenamiento externo (`5 UFP`).
    En total obtuvimos **84 UFP (Puntos de Función Sin Ajustar)**.»

- **[06:00 – 07:00 | Diap. 8: Estimación PERT, Simulación Monte Carlo y Presupuesto]**
  - «Con una productividad de `8 horas-persona/UFP`, obtuvimos un esfuerzo base nominal **P50 de 672 horas (`S/ 26,880`)**. Para modelar la incertidumbre usamos **PERT (estimación de tres puntos)** bajo distribución Beta: Optimista `O = 571 h`, Más Probable `M = 672 h` y Pesimista `P = 907 h`, dando una media esperada $T_E = \frac{O + 4M + P}{6} = \mathbf{694.3\text{ h}}$.»
  - «Mediante **Simulación Monte Carlo**, calculamos el **percentil P80** —el esfuerzo que nos da un 80% de probabilidad estadística de cumplir sin sobrecostos—, fijando el compromiso en **810 horas-persona (`S/ 32,400.00`)**.»

- **[07:00 – 08:00 | Diap. 9: Gestión de Riesgos ISO 16085 y Matriz de Conciliación]**
  - «Bajo **ISO/IEC/IEEE 16085:2021**, identificamos **12 riesgos** (técnicos, de gestión y externos) en una matriz `5×5`, calculando su **Exposición al Riesgo ($ER = Probabilidad \times Impacto$)**. Fijamos un umbral obligatorio **$ER \ge 12$** para acciones de **mitigación** (preventivas, como compresión de imágenes `RT-01` o control de *Scope Creep* —crecimiento descontrolado del alcance— en `RG-03`) y planes de **contingencia** (reactivos ante un *trigger* o disparador).»
  - «Finalmente, aplicamos la **Matriz de Conciliación** para evitar la **doble contabilización**: `672 h` base P50 + `54 h` de mitigaciones proactivas + `84 h` de reserva probabilística = exactamente **`810 horas`**.»
  - *Pase:* «Ahora [Nombre Integrante 3] demostrará cómo todo este análisis se materializó en nuestra solución web funcional.»

---

### INTEGRANTE 3 — La Solución (`koki-erp/`) y Demo en Vivo (`08:00 – 12:00`)

- **[08:00 – 08:45 | Diap. 10: Arquitectura de la Solución MVP]**
  - «Nuestra solución es el **MVP (Producto Mínimo Viable)** **`koki-erp/`**, construido con **Astro 7, React 19, Tailwind CSS v4 y TypeScript estricto**.»
  - «Aplicamos una **arquitectura en 3 capas desacopladas**: el *Dominio puro* (`reglasNegocio.ts` y `permisos.ts`), la *Capa de Datos* (`store.ts`) y la *Capa de Presentación* (7 vistas responsive). Gracias a este **desacople**, hoy operamos con **`localStorage`** y datos semilla para garantizar resiliencia total en taller y en esta demo, pudiendo migrar a PostgreSQL en v2 cambiando un solo archivo.»
  - «Cada dolor detectado tiene su módulo: Dashboard KPIs y Caja eliminan los cuadernos; el Cotizador elimina precios inconsistentes; Taller y Despacho eliminan bosquejos ambiguos; Almacén con **CRUD completo** (*Crear, Leer, Actualizar y Eliminar*) y **Rastreo Público** eliminan quiebres de stock y llamadas.»

- **[08:45 – 12:00 | Diap. 11 + Demo en Vivo en `http://localhost:4321`]**
  *(Pulsar `Demo` en la barra superior antes de empezar.)*
  1. **`/` y `/cotizador`:** Mostrar los 4 KPIs gerenciales y calcular un mueble a medida en tiempo real (planchas, `% merma`, herrajes, mano de obra y `% margen` → anticipo mínimo 50%). Guardar 1 cotización.
  2. **`/caja` (Prueba negativa en vivo):** Intentar cobrar un anticipo menor al 50% (`S/ 100`) → **el sistema bloquea la transacción** haciendo cumplir la regla de negocio. Corregir al 50%, ingresar DNI válido y generar Pedido + Orden de Trabajo + código de rastreo.
  3. **`/taller` y `/despacho`:** Avanzar el pedido en el tablero de estados, mostrar la **Ficha Técnica de Despiece** editable e imprimible, y en `/despacho` probar el bloqueo de entrega cuando existe saldo pendiente → cobrar contra entrega → confirmar entrega.
  4. **`/inventario` (CRUD + Retazos):** Mostrar alertas de stock mínimo, crear/editar/filtrar un insumo y registrar un retazo (`0.80 × 0.60 m` → `RETAZO_REAPROVECHABLE`).
  5. **Seguridad RBAC + `/rastreo`:** «Para demostrar **RBAC (Control de Acceso Basado en Roles)** —donde los permisos se asignan al rol del usuario y no individualmente— cambio el perfil de `Admin` a `Transportista`: aparecen los candados en la navegación y el inventario pasa a modo solo lectura. Cierro en **`/rastreo`** consultando `KOKI-2026` como cliente, viendo el avance sin exponer datos financieros.»
  - *Pase:* «Con la solución validada en vivo, [Nombre Integrante 4] cerrará con nuestra trazabilidad RTM, auditoría SQA y conclusiones.»

---

### INTEGRANTE 4 — Trazabilidad RTM, Auditoría SQA y Conclusiones (`12:00 – 16:00`)

- **[12:00 – 14:00 | Diap. 12: Trazabilidad RTM y Bitácora SQA (Quality Gate)]**
  - «Para asegurar calidad durante todo el proceso aplicamos **SQA (Aseguramiento de la Calidad del Software)** y distinguimos entre **Verificación** (*¿construimos el sistema correctamente según los modelos y estándares?*) y **Validación** (*¿construimos el sistema correcto que resuelve el problema real de Mueblería Koki?*).»
  - «Construimos la **RTM (Matriz de Trazabilidad de Requisitos)** con **100% de cobertura**, garantizando que cada necesidad de Mueblería Koki esté enlazada hasta el código, el caso de prueba y la aceptación —sin requisitos huérfanos.»
  - «En nuestra inspección estática levantamos **8 hallazgos SQA reales (`OBS-01` a `OBS-08`)** y cerramos los 8 al 100%: por ejemplo, eliminamos notificaciones WhatsApp no pedidas por ser **Gold Plating** (*agregar funcionalidades fuera del alcance que consumen esfuerzo sin valor aprobado*), corregimos tipos de datos `String` a `Decimal(10,2)`, cuantificamos `RNF-01` ($\le 1.5\text{ s}$) y reemplazamos un 20% arbitrario de contingencia por la Matriz de Conciliación P50/P80.»
  - «Con **0 defectos críticos abiertos** y una **volatilidad de requisitos** de apenas `3.2%` (por debajo del umbral saludable del 10%), emitimos el dictamen **Quality Gate Sign-Off: APROBADO** —la compuerta formal que autoriza el cierre técnico.»

- **[14:00 – 16:00 | Diap. 13: Conclusiones y Cierre]**
  - «En conclusión:
    1. **Proceso riguroso y trazable:** recorrimos desde la elicitación en Mueblería Koki hasta un MVP ejecutable con 100% de trazabilidad RTM y 8/8 hallazgos SQA cerrados.
    2. **Planificación cuantitativa defendible:** la integración de IFPUG (`84 UFP`), PERT/Monte Carlo (`P80 = 810 h` / `S/ 32,400`) y Riesgos ISO 16085 sin doble contabilización sustenta la viabilidad del proyecto.
    3. **Solución funcional y escalable:** `koki-erp/` resuelve hoy los problemas operativos con reglas de negocio estrictas, RBAC real y CRUD completo, con una arquitectura en 3 capas lista para escalar a PostgreSQL y facturación SUNAT en la siguiente fase.»
  - «Muchas gracias por su atención. Quedamos atentos a sus preguntas.»

---

## 3. Glosario Técnico Rápido de Análisis de Sistemas (Repaso para Preguntas del Jurado)

| Término Especial | Definición Breve y Clara para Responder al Jurado |
| :--- | :--- |
| **Elicitación** | Proceso sistemático de descubrir y recopilar necesidades reales de los *stakeholders* (entrevistas, observación, talleres), antes de redactar requisitos formales. |
| **SRS (ISO/IEC/IEEE 29148)** | *Software Requirements Specification*: contrato técnico formal que especifica requisitos sin ambigüedad (*"El sistema deberá..."*). |
| **RF vs. RN vs. RNF** | **RF** = qué hace el sistema; **RN** = política del negocio que restringe la acción; **RNF (ISO 25010)** = atributo de calidad medible (rendimiento, seguridad, usabilidad). |
| **RUP (LCO, LCA, IOC, PR)** | Proceso iterativo en 4 fases cerradas por hitos: *LCO* (objetivos), *LCA* (arquitectura estable), *IOC* (capacidad operativa inicial) y *PR* (lanzamiento). |
| **Composición fuerte (UML)** | Relación todo-parte donde la parte no existe sin el todo (si no hay `Pedido`, no existe su `OrdenProduccion`). |
| **INVEST & BDD Gherkin** | **INVEST** evalúa calidad de Historias de Usuario; **BDD Gherkin** (*Given-When-Then*) las vuelve criterios ejecutables (*Living Requirements*). |
| **DoR / DoD** | *Definition of Ready* (requisitos mínimos para iniciar una historia) y *Definition of Done* (criterios obligatorios para considerarla terminada). |
| **WBS / EDT (Regla 100%)** | Desglose jerárquico que cubre el 100% del alcance del proyecto en paquetes verificables, evitando omisiones y trabajo innecesario. |
| **IFPUG / UFP** | Método estándar para medir tamaño funcional del software contando datos (`ILF`, `EIF`) y transacciones (`EI`, `EO`, `EQ`) sin depender del lenguaje. |
| **PERT & Monte Carlo (P50/P80)** | **PERT** pondera escenarios Optimista/Probable/Pesimista; **Monte Carlo** simula miles de escenarios para hallar el percentil de confianza (`P80` = 80% de certeza). |
| **Scope Creep & Gold Plating** | **Scope Creep:** crecimiento no controlado del alcance por pedidos externos; **Gold Plating:** añadir funciones no solicitadas por iniciativa del equipo (ej. `OBS-02`). |
| **Matriz de Conciliación** | Herramienta que separa esfuerzo base (`P50`), mitigaciones proactivas y reserva probabilística (`P80`) para evitar **doble contabilización** en el presupuesto. |
| **RBAC** | *Role-Based Access Control*: control de acceso donde los permisos se asignan a roles (`Admin`, `Caja`, `Carpintero`, `Transportista`) y no usuario por usuario. |
| **RTM & V&V** | **RTM:** matriz que demuestra trazabilidad de extremo a extremo; **Verificación** = cumplir especificaciones técnicas; **Validación** = satisfacer la necesidad real del cliente. |
| **Quality Gate Sign-Off** | Compuerta formal de cierre SQA que aprueba la entrega solo cuando los defectos críticos están en `0` y la volatilidad de requisitos está controlada (`< 10%`). |
