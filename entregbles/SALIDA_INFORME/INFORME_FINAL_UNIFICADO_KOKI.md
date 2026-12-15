# INFORME UNIFICADO DE ANÁLISIS DE SISTEMAS, PLANIFICACIÓN, GESTIÓN DE RIESGOS Y AUDITORÍA SQA
## Caso Integrador: Sistema Web de Gestión para Mueblería Koki

**Universidad Nacional Jorge Basadre Grohmann (UNJBG)**  
**Escuela Profesional de Ingeniería en Informática y Sistemas (ESIS)**  
**Asignatura:** Análisis de Sistemas | **Ciclo Académico:** 2026-II  
**Documento Base Consolidado y Ampliado:** *Análisis de Sistemas . INICIO-FIN (2)* con Anexos Normativos e Ingeniería de Software (ISO/IEC/IEEE 29148, ISO/IEC 25010, IFPUG, ISO/IEC/IEEE 16085, BDD, ISO/IEC 29110).

---

## 1. INTRODUCCIÓN Y MARCO CONCEPTUAL

En el entorno operativo de las pequeñas y medianas empresas dedicadas a la fabricación y comercialización de bienes a medida, la gestión eficiente de los flujos de información representa un factor crítico para la sostenibilidad y competitividad del negocio. En el caso específico de **Mueblería Koki** (empresa ubicada en Tacna especializada en muebles de melamina para hogar y oficina), la administración comercial, el control de inventarios, la programación de talleres de producción y el registro financiero se han ejecutado históricamente mediante procedimientos manuales e informales: anotaciones en cuadernos de papel, coordinación verbal por canales de mensajería instantánea y estimación empírica de insumos.

Esta falta de sistematización genera problemas operativos recurrentes, tales como cuellos de botella en la atención presencial, sobrecarga de trabajo en caja, errores en la transmisión de bosquejos y medidas hacia el taller de carpintería, compras extemporáneas de materia prima y llamadas constantes de clientes solicitando el estado de sus pedidos.

El presente informe consolida el estudio completo de **Análisis de Sistemas e Ingeniería de Requisitos** aplicado a Mueblería Koki. Integra de manera unificada el documento base de diagnóstico con los anexos técnicos avanzados exigidos por los estándares internacionales de ingeniería de software: modelado lógico de datos y procesos (**DFD y OMG UML 2.5.1**), escenarios ejecutables (**BDD**), estimación de tamaño funcional y costo (**Puntos de Función IFPUG / PERT / Monte Carlo**), gestión de riesgos (**ISO/IEC/IEEE 16085:2021**), auditoría estática (**SQA e ISO/IEC 29110**), gobernanza de configuración (**SCM**) y evidencia verificable del **MVP funcional**.

---

## 2. OBJETIVOS Y MARCO METODOLÓGICO HÍBRIDO (RUP + SCRUM)

### 2.1. Objetivos del Estudio
1. **Objetivo General:** Analizar, especificar, modelar y planificar el sistema web de gestión de Mueblería Koki, garantizando la trazabilidad bidireccional desde las necesidades institucionales hasta la auditoría SQA del software.
2. **Objetivos Específicos:**
   - Elicitar las necesidades crudas de los interesados mediante entrevistas semiestructuradas, observación de campo y talleres de negociación.
   - Transformar la información de campo en Requisitos Funcionales (`RF`) bajo **ISO/IEC/IEEE 29148:2018** y Requisitos No Funcionales (`RNF`) según **ISO/IEC 25010:2023**.
   - Modelar la circulación lógica de información mediante Diagramas de Flujo de Datos (`DFD` Niveles 0.0 a 1) y diagramas estructurales/dinámicos en **UML 2.5.1**.
   - Formular el Backlog de Historias de Usuario evaluadas con criterios **INVEST** y construir escenarios ejecutables **BDD Gherkin**.
   - Desarrollar la Línea Base de Alcance (**WBS / EDT 100%**) y calcular el tamaño funcional del sistema en **Puntos de Función No Ajustados (UFP)**.
   - Cuantificar el esfuerzo y costo mediante estimación probabilística **PERT** y simulación **Monte Carlo** (percentiles P50 y P80).
   - Formular el Registro de Riesgos según **ISO/IEC/IEEE 16085:2021**, estableciendo matrices de exposición `5×5`, umbrales de tratamiento (`ER ≥ 12`) y la Matriz de Conciliación para prevenir la doble contabilización.
   - Demostrar la cobertura total del proyecto mediante una Matriz Maestra de Trazabilidad End-to-End (**RTM de 18 eslabones**), auditoría de defectos (`H-01` a `H-08`), gobernanza SCM, auditoría **ISO/IEC 29110** y dictamen de cierre **Quality Gate (Sign-Off)**.

### 2.2. Enfoque Metodológico Híbrido (RUP + Scrum)
Para equilibrar la rigurosidad documental y la agilidad operacional en un horizonte cerrado de desarrollo (**28 días calendario divididos en 4 Sprints de 1 semana**), el proyecto adopta una metodología híbrida:
- **Rational Unified Process (RUP)** actúa como el contenedor de gobierno de ingeniería, arquitectura, modelado UML, especificación formal SRS y trazabilidad contractual a lo largo de sus cuatro fases: *Inicio (Sprint 0)*, *Elaboración (Sprint 1)*, *Construcción (Sprints 2 y 3)* y *Transición (Sprint 4)*.
- **Scrum** impulsa la cadencia de ejecución diaria, la gestión del Product Backlog, las ceremonias de sincronización (*Daily Scrum, Sprint Planning, Backlog Refinement, Sprint Review, Retrospective*) y la entrega continua de incrementos funcionales inspeccionables.

| Fase RUP | Iteración Scrum | Enfoque de Ingeniería y Entregables Clave |
| :--- | :--- | :--- |
| **Inicio** | Sprint 0 (Días 1–3) | Definición de visión, alcance, Ficha del Caso, matriz de stakeholders, Working Agreement y setup de infraestructura. |
| **Elaboración** | Sprint 1 (Días 4–10) | Elicitaciones de campo, Catálogo v1.0, DFD Contexto/Nivel 0/Nivel 1, Casos de Uso UML, Arquitectura Base y SRS ISO 29148. |
| **Construcción** | Sprints 2 y 3 (Días 11–24) | Historias de Usuario, escenarios BDD Gherkin, WBS 100%, conteo IFPUG, desarrollo incremental, pruebas unitarias y de integración. |
| **Transición** | Sprint 4 (Días 25–28) | Pruebas de aceptación UAT, evaluación ISO 16085/29110, bitácora de hallazgos SQA, despliegue, capacitación y Sign-Off. |

---

## 3. RESULTADOS DEL ANÁLISIS DE NEGOCIO Y ELICITACIÓN (KOKI MUEBLES)

### 3.1. Situación Problemática y Ficha del Caso

| Campo | Descripción de la Ficha del Caso |
| :--- | :--- |
| **Nombre del Sistema** | Sistema Web Integrado de Gestión Comercial, Inventarios, Producción y Caja (Mueblería Koki) |
| **Organización / Contexto** | Empresa Mueblería Koki - Tacna (Venta de muebles en melamina para hogar y oficina) |
| **Problema Principal** | Registro deficiente en cuadernos de papel; retrasos en cotización; falta de especificaciones claras para carpintería; ausencia de control dinámico de stock de melamina e insumos; nula visibilidad del avance de fabricación para el cliente. |
| **Objetivo del Análisis** | Comprender el proceso comercial/productivo y especificar los requisitos formales para el desarrollo de un panel web de gestión. |
| **Usuarios Principales** | Dueño, Cotizador humano (dueña/diseñador), Empleado/Vendedor, Carpintero/Taller, Cajera y Cliente. |
| **Proceso Principal** | Recepción de solicitud con imagen → Cotización humana → Conversión a pedido → Orden de producción → Fabricación en taller Kanban → Rastreo web. |
| **Alcance Inicial (MVP)** | Módulo de Solicitudes, Cola de Cotización, Inventario con Semáforo de Stock, Monitoreo de Caja Diaria, Panel Kanban de Taller y Portal Público de Rastreo. |
| **Fuera de Alcance** | Rastreo GPS en tiempo real de vehículos de transporte, facturación electrónica SUNAT compleja en tiempo real, aplicación móvil nativa y automatización de máquinas de corte externo. |
| **Supuestos Operativos** | Personal con manejo digital básico; preferencia por panel web responsivo; tienda con equipo de cómputo único; conectividad móvil en taller. |

### 3.2. Matriz de Stakeholders (ST-001 a ST-007)

| ID | Stakeholder | Rol en la Organización | Interés / Necesidad Principal | Influencia | Prioridad |
| :---: | :--- | :--- | :--- | :---: | :---: |
| **ST-001** | Dueño de la Empresa | Gestión General y Supervisión | Controlar ventas totales, ingresos de caja e inventario sin depender de cuadernos. | Alta | Alta |
| **ST-002** | Cotizador Humano | Definición de Precios | Recibir solicitudes con especificaciones e imagen referencial obligatoria para fijar precios y notas. | Alta | Alta |
| **ST-003** | Vendedor / Empleado | Atención Comercial | Registrar solicitudes, consultar catálogo/precios y convertir cotizaciones aceptadas en órdenes. | Media | Alta |
| **ST-004** | Carpintero de Taller | Fabricación y Producción | Recibir órdenes de trabajo claras con medidas exactas y actualizar el avance del mueble. | Media | Alta |
| **ST-005** | Cliente | Comprador / Usuario Final | Solicitar presupuestos y consultar el estado de fabricación en línea mediante código único. | Media | Media |
| **ST-006** | Cajera / Contabilidad | Control Financiero | Registrar ingresos y egresos diarios por diversos medios de pago y emitir comprobantes. | Media | Alta |
| **ST-007** | Administrador de TI | Soporte e Infraestructura | Garantizar un panel web de alta disponibilidad, rápido, seguro y con respaldo periódico. | Alta | Alta |

### 3.3. Registro de Necesidades Crudas (N-001 a N-007)

| ID | Stakeholder | Expresión Cruda de Necesidad | Problema Relacionado Identificado |
| :---: | :--- | :--- | :--- |
| **N-001** | Dueño | *"Quiero organizar las ventas, compras y el stock de melamina que queda sin usar cuadernos."* | Apuntes en papel propensos a pérdidas, manchado y errores de suma manual. |
| **N-002** | Vendedor | *"Necesitamos un canal rápido para enviar la idea del cliente al cotizador y saber cuánto cobrarle."* | Demora por WhatsApp; precios poco claros o inconsistentes. |
| **N-003** | Cotizador | *"Necesito que me manden el tipo de mueble, color, medidas e imagen obligatoria para cotizar bien."* | Solicitudes incompletas que generan cuellos de botella. |
| **N-004** | Carpintero | *"Necesitamos recibir las órdenes con las medidas exactas y la foto de referencia para no armar mal."* | Falta de planos en taller; retrasos por discrepancias de corte. |
| **N-005** | Dueño / Empleados | *"Queremos saber cuándo se está acabando la melamina o bisagras antes de quedarnos en cero."* | Reposición empírica cuando los insumos ya se agotaron. |
| **N-006** | Dueño / Caja | *"Queremos registrar todos los pagos del día por Yape, Plin o efectivo y saber el saldo diario."* | Pagos dispersos con arqueos confusos al cierre del día. |
| **N-007** | Cliente | *"Quiero saber en qué etapa va mi mueble sin tener que llamar a la tienda a cada rato."* | Llamadas constantes que interrumpen la atención presencial. |

### 3.4. Requisitos de Usuario (RU-01 a RU-07) y Reglas de Negocio (RN-01 a RN-08)

**Requisitos de Usuario (RU):**
- **RU-01 (Empleado):** Registrar tipo de mueble, características, color de melamina e imagen obligatoria, enviándolos a la cola de cotización.
- **RU-02 (Cotizador):** Listar solicitudes pendientes, revisar la imagen/medidas y registrar el precio final con una nota explicativa.
- **RU-03 (Empleado):** Comunicar el precio cotizado y, tras la aprobación del cliente, convertir la cotización en pedido u orden de taller.
- **RU-04 (Dueño/Empleado):** Administrar el catálogo de insumos (alta, edición, baja) y visualizar el semáforo automático de stock.
- **RU-05 (Cajera/Dueño):** Registrar movimientos diarios de caja (ingresos/egresos) especificando medio de pago y tipo de comprobante.
- **RU-06 (Carpintero):** Visualizar la lista de órdenes de producción activas en un tablero y avanzar su estado de fabricación linealmente.
- **RU-07 (Cliente):** Consultar el estado situacional del pedido introduciendo un código de seguimiento web único.

**Reglas de Negocio (RN):**
- **RN-01:** La adjunción de una imagen referencial es obligatoria para registrar cualquier solicitud de cotización.
- **RN-02:** Únicamente las solicitudes en estado `COTIZADA` pueden ser convertidas en pedidos y enviadas al taller.
- **RN-03:** El precio final del mueble es fijado de forma exclusiva por el cotizador humano; el cálculo algorítmico actúa como valor sugerido.
- **RN-04:** Semáforo de inventario dinámico: `ROJO` si `stock ≤ stock_mínimo`; `AMARILLO` si `stock ≤ 1.5 × stock_mínimo`; `VERDE` en otro caso.
- **RN-05:** Todo movimiento de caja debe registrarse estrictamente como `INGRESO` o `EGRESO`, con monto numérico `> 0`.
- **RN-06:** Comprobantes admitidos: `BOLETA`, `FACTURA` o `BOLETA_SIMPLE`.
- **RN-07:** Flujo de estados de fabricación lineal e irreversible: `EN_ESPERA → CORTE_MELAMINA → EN_ARMADO → TERMINADO`.
- **RN-08:** Medios de pago válidos: `Efectivo`, `Yape`, `Plin`, `Transferencia Bancaria` y `Tarjeta`.

### 3.5. Especificación Formal de Requisitos Funcionales (ISO/IEC/IEEE 29148:2018)
- **RF-01:** El sistema deberá permitir al empleado registrar una solicitud de cotización capturando tipo de mueble, características, color de melamina y carga obligatoria de imagen referencial.
- **RF-02:** El sistema deberá permitir al cotizador listar las solicitudes en estado `PENDIENTE`, revisar sus especificaciones e imagen, y registrar el precio final (`> 0`) junto con una nota explicativa.
- **RF-03:** El sistema deberá permitir al empleado convertir una solicitud `COTIZADA` en pedido confirmado, generando un código único de seguimiento web (`UUID`) y creando la orden de producción en estado `EN_ESPERA`.
- **RF-04:** El sistema deberá permitir al usuario autorizado realizar el mantenimiento de insumos (alta, edición, baja lógica) y calcular automáticamente el semáforo de stock según `RN-04`.
- **RF-05:** El sistema deberá permitir a la cajera o dueño registrar movimientos de caja del día (`INGRESO`/`EGRESO` `> 0`), medio de pago y comprobante, calculando el saldo diario consolidado.
- **RF-06:** El sistema deberá permitir al carpintero visualizar las órdenes activas en un panel de taller y actualizar el estado de fabricación respetando la secuencia lineal (`RN-07`).
- **RF-07:** El sistema deberá permitir a cualquier cliente consultar el estado de fabricación ingresando su código de seguimiento en el portal web público, mostrando etapa actual y fechas estimadas.

### 3.6. Requisitos No Funcionales (ISO/IEC 25010:2023)
- **RNF-01 (Eficiencia de Desempeño):** Tiempo máximo de respuesta ≤ `1.5 segundos` bajo carga sostenida de hasta `300 usuarios concurrentes`.
- **RNF-02 (Seguridad - Control de Acceso):** Restringir funcionalidades y vistas mediante autenticación basada en roles (*Empleado, Cotizador, Dueño, Carpintero, Caja*) y cifrado hash seguro de contraseñas.
- **RNF-03 (Capacidad de Interacción):** Interfaz del portal de rastreo autodescriptiva y responsive para móviles/tablets sin manuales.
- **RNF-04 (Compatibilidad - Interoperabilidad):** Servicios API REST con formato JSON bajo HTTPS (`TLS 1.3`).

---

## 4. MODELADO ESTRUCTURADO DE PROCESOS (DFD)

- **DFD Nivel 0.0 (Contexto):** Proceso central `0.0 SISTEMA DE GESTIÓN KOKI` interactuando con 4 entidades externas: `CLIENTE`, `EMPLEADO / VENDEDOR`, `COTIZADOR` y `CARPINTERO / TALLER`.
- **DFD Nivel 0 (Procesos Core):** 6 procesos (`1.0 Registrar Solicitud`, `2.0 Procesar Cotización`, `3.0 Convertir en Pedido y Orden`, `4.0 Administrar Inventario y Semáforo`, `5.0 Monitorear Caja Diaria`, `6.0 Gestionar Producción`) y 5 almacenes (`D1 Solicitudes_Cotización`, `D2 Pedidos_Ventas`, `D3 Ordenes_Producción`, `D4 Insumos_Inventario`, `D5 Movimientos_Caja`).
- **DFD Nivel 1 (Zoom Proceso 3.0):** Descompuesto en `3.1 Validar Estado Cotizada`, `3.2 Registrar Pedido y Generar UUID`, `3.3 Crear Orden de Producción` y `3.4 Actualizar Solicitud a En Contrato`, cumpliendo estrictamente la **Regla de Balanceo de Flujos**.

---

## 5. MODELADO ORIENTADO A OBJETOS (OMG UML 2.5.1)

- **Diagrama de Clases de Dominio:** Entidades `Cliente`, `SolicitudCotizacion`, `Pedido`, `OrdenProduccion`, `Insumo` y `MovimientoCaja` con atributos privados, tipos estrictos (`Decimal` para montos) y relaciones de composición fuerte (`SolicitudCotizacion 1 -- 0..1 Pedido`, `Pedido 1 -- 1 OrdenProduccion`).
- **Diagrama de Despliegue:** Navegador Web ligero (*Astro + React + Tailwind*) → HTTPS/TLS 1.3 → Capa de Servicios / BaaS → Persistencia relacional y almacenamiento de referencias.
- **Diagrama de Paquetes:** 3 capas desacopladas (`Presentación UI`, `Servicios de Dominio`, `Capa de Datos`).
- **Diagramas de Comportamiento (`RF-01` a `RF-07`):** Casos de Uso (`UCD`), Actividades y Secuencia almacenados en `DIAGRAMAS_DE_CLASE/` y `Diagramas_KOKI_completo.pdf`.

---

## 6. ANEXO AGILE & BDD: HISTORIAS DE USUARIO Y ESCENARIOS GHERKIN

### 6.1. Product Backlog e Historias de Usuario (INVEST)

| ID HU | RF Asoc. | Historia de Usuario (Enunciado INVEST) | Story Points | Prioridad |
| :---: | :---: | :--- | :---: | :---: |
| **HU-01** | RF-01 | Como vendedor de tienda, quiero registrar una solicitud de cotización con tipo de mueble, color e imagen obligatoria, para que el cotizador disponga de información completa. | 5 SP | Alta |
| **HU-02** | RF-02 | Como cotizador humano, quiero listar solicitudes pendientes y registrar el precio final con una nota, para responder formalmente la cotización. | 3 SP | Alta |
| **HU-03** | RF-03 | Como vendedor, quiero convertir una cotización aceptada en pedido y orden de taller, para iniciar fabricación e informar código de rastreo. | 8 SP | Alta |
| **HU-04** | RF-04 | Como dueño, quiero gestionar el inventario de insumos y ver el semáforo de stock, para prevenir desabastecimiento de melamina. | 5 SP | Alta |
| **HU-05** | RF-05 | Como cajera, quiero registrar ingresos y egresos diarios con medio de pago y comprobante, para mantener el arqueo automatizado. | 5 SP | Alta |
| **HU-06** | RF-06 | Como carpintero, quiero visualizar órdenes activas en un tablero Kanban y avanzar su estado, para organizar el trabajo diario. | 5 SP | Alta |
| **HU-07** | RF-07 | Como cliente, quiero consultar el estado de mi pedido por código en el portal web, para conocer el avance sin llamar a la tienda. | 3 SP | Media |

### 6.2. Escenarios Ejecutables BDD Gherkin (Living Requirements)
- **Escenario 1 (`RF-01` — Registro exitoso):** Dado que el vendedor está en el panel de solicitudes con conexión activa, cuando ingresa *"Escritorio Ejecutivo"*, *"Melamina Cedro"* y adjunta `escritorio_cedro.jpg` (2.5 MB), entonces se guarda en estado `PENDIENTE` y muestra confirmación.
- **Escenario 2 (`RF-03` — Scenario Outline rechazo de conversión):** Bloquea conversión de solicitudes en estado `PENDIENTE` (`SOL-2026-001`), `RECHAZADA` (`SOL-2026-004`) o `EN_CONTRATO` (`SOL-2026-009`) sin crear orden en taller.

---

## 7. ANEXO ESTIMACIÓN, WBS Y EXPEDIENTE DE PLANIFICACIÓN PRELIMINAR V1.0

### 7.1. Línea Base de Alcance: WBS / EDT 100%
- `1.1` Módulo de Solicitudes de Cotización (`RF-01`): Formulario captura/imagen + API persistencia `PENDIENTE`.
- `1.2` Módulo de Cotización y Precios (`RF-02`): Cola de pendientes + Algoritmo sugerido y validación precio final.
- `1.3` Módulo de Pedidos y Orden de Producción (`RF-03`): Generador UUID + Servicio transaccional Pedido/Orden.
- `1.4` Módulo de Inventario y Semáforo (`RF-04`): CRUD insumos + Lógica semáforo Rojo/Amarillo/Verde.
- `1.5` Módulo de Monitoreo de Caja Diaria (`RF-05`): Registro Ingresos/Egresos + Consolidador por medios de pago.
- `1.6` Módulo de Taller Kanban (`RF-06`): Tablero Kanban + Controlador de transiciones lineales.
- `1.7` Módulo de Portal de Rastreo Público (`RF-07`): Interfaz consulta pública por código UUID.

### 7.2. Medición de Tamaño Funcional (Puntos de Función IFPUG / UFP)

| ID | Componente Funcional / Transacción | Tipo | DET | RET/FTR | Complejidad | Subtotal PF |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| **F-01** | Registrar Solicitud de Cotización (`RF-01`) | EI | 6 | 2 | Media | 4 UFP |
| **F-02** | Responder Cotización con Precio (`RF-02`) | EI | 5 | 2 | Media | 4 UFP |
| **F-03** | Convertir Cotización en Pedido (`RF-03`) | EI | 8 | 3 | Alta | 6 UFP |
| **F-04** | Mantenimiento CRUD Insumo (`RF-04`) | EI | 5 | 1 | Baja | 3 UFP |
| **F-05** | Registrar Movimiento de Caja (`RF-05`) | EI | 6 | 2 | Media | 4 UFP |
| **F-06** | Avanzar Estado de Fabricación (`RF-06`) | EI | 4 | 2 | Media | 4 UFP |
| **F-07** | Generar Resumen Diario de Caja (`RF-05`) | EO | 7 | 2 | Media | 5 UFP |
| **F-08** | Emitir Orden de Producción Taller (`RF-03`) | EO | 9 | 3 | Alta | 7 UFP |
| **F-09** | Consultar Inventario con Semáforo (`RF-04`) | EQ | 5 | 1 | Baja | 3 UFP |
| **F-10** | Consultar Pedido por Código UUID (`RF-07`) | EQ | 6 | 2 | Media | 4 UFP |
| **D-01..05** | 5 Archivos Lógicos Internos (`Solicitud`, `Pedido`, `Orden`, `Insumo`, `Caja`) | ILF | 6–10 | 1 | Baja (7 c/u) | 35 UFP |
| **E-01** | Servicio Externo Almacenamiento Storage | EIF | 3 | 1 | Baja | 5 UFP |
| **TOTAL** | **Tamaño Funcional Total SWMU Koki** | — | — | — | — | **84 UFP** |

### 7.3. Conversión a Esfuerzo P50, PERT y Simulación Monte Carlo P80
- **Productividad Promedio:** `8 horas-persona / UFP` → **Esfuerzo Base Nominal (P50):** `84 × 8 = 672 horas-persona`.
- **Distribución por Fases:** Análisis y Requisitos 15% (`100.8 h`), Diseño y Arquitectura 15% (`100.8 h`), Construcción 45% (`302.4 h`), Pruebas y SQA 25% (`168.0 h`).
- **Estimación PERT / Monte Carlo:** Optimista `O = 571 h`, Más Probable `M = 672 h`, Pesimista `P = 907 h` → Media PERT `T_E = (571 + 4×672 + 907)/6 = 694.3 h`. Percentil **P50 = 672 h** | Percentil **P80 = 810 h**.
- **Presupuesto Monetario (tarifa S/ 40.00/h):** Base P50 = `S/ 26,880.00` | Compromiso P80 con reserva = **`S/ 32,400.00`**.

---

## 8. ANEXO GESTIÓN DE RIESGOS SEGÚN ISO/IEC/IEEE 16085:2021

### 8.1. Registro de 12 Riesgos y Matriz de Exposición `5×5` (Umbral `ER ≥ 12`)

| ID | Categoría | Riesgo (Resumen Causa → Evento → Consecuencia) | P | I | ER | Nivel / Decisión |
| :---: | :--- | :--- | :---: | :---: | :---: | :--- |
| **RT-01** | Técnico | Falta pruebas de carga → fallo subida fotos en móvil → solicitudes bloqueadas | 4 | 4 | **16** | Roja · Mitigación prioritaria |
| **RT-02** | Técnico | Consultas SQL sin índices → semáforo lento → degradación en tienda | 3 | 4 | **12** | Naranja · Mitigación obligatoria |
| **RT-03** | Técnico | Validación insuficiente en cotizador → precios en cero → pérdidas | 3 | 5 | **15** | Naranja · Mitigación obligatoria |
| **RT-04** | Técnico | Falta de RBAC en MVP → usuarios no autorizados editan caja/stock | 2 | 5 | **10** | Amarilla · Seguridad especial *(resuelto en MVP Sec. 15)* |
| **RG-01** | Gestión | Retrasos calibración cotizador → demora pruebas aceptación | 4 | 3 | **12** | Naranja · Mitigación obligatoria |
| **RG-02** | Gestión | Estimaciones no validadas en taller → vistas Kanban exceden horas | 3 | 3 | **9** | Amarilla · Monitoreo |
| **RG-03** | Gestión | Cambios de alcance no registrados (SUNAT) → desborde Sprint | 4 | 4 | **16** | Roja · Control de Cambios (CCB) |
| **RG-04** | Gestión | Falta de Daily continuas → bloqueos FE/BE sin resolver | 3 | 3 | **9** | Amarilla · Monitoreo |
| **RE-01** | Externo | Señal inestable de internet en taller → desconexiones Kanban | 4 | 3 | **12** | Naranja · Mitigación obligatoria |
| **RE-02** | Externo | Demora en fotos previas → catálogo inicial incompleto | 2 | 2 | **4** | Verde · Aceptar |
| **RE-03** | Externo | Cortes de energía en Tacna → apagado PC de tienda | 2 | 4 | **8** | Amarilla · Monitoreo |
| **RE-04** | Externo | Variaciones precio melamina → cotizaciones antiguas desactualizadas | 3 | 3 | **9** | Amarilla · Monitoreo |

### 8.2. Matriz de Conciliación y Prevención de Doble Contabilización

| Categoría de Esfuerzo | Horas-Persona | Sustento Técnico |
| :--- | :---: | :--- |
| **Esfuerzo Base Nominal (P50)** | `672 hrs` | Trabajo estándar WBS 1.1 a 1.7 (desarrollo, unitarias y QA básico). |
| **Mitigaciones Proactivas (`ER ≥ 12`)** | `+54 hrs` | Compresión cliente `RT-01` (16h), Índices `RT-02` (8h), Validaciones `RT-03` (10h), Talleres `RG-01` (10h), Modos Offline `RE-01` (10h). |
| **Reserva de Contingencia (P80)** | `+84 hrs` | Fondo probabilístico Monte Carlo para riesgos residuales y *triggers*. |
| **COMPROMISO TOTAL INTEGRADO (P80)** | **`810 hrs`** | Presupuesto total defensible (**S/ 32,400.00**) sin doble contabilización. |

---

## 9. ANEXO AUDITORÍA SQA, VERIFICACIÓN & VALIDACIÓN (V&V) Y CIERRE

- **Matriz Maestra de Trazabilidad End-to-End (18 Eslabones):** Cobertura `100%` desde `1. Necesidad (N-002/003)` → `2. RF-01/02` → `3. RN-01/03` → `4. DFD 1.0/2.0` → `5. UCD` → `6. Modelo Análisis` → `7. Diseño` → `8. HU-01/02` → `9. Sprint` → `10. Tarea` → `11. Git Branch` → `12. PR` → `13. Componente` → `14. Build` → `15. Caso Prueba` → `16. Evidencia QA` → `17. Release` → `18. Aceptación`.
- **Bitácora SQA de Hallazgos (`OBS-01` a `OBS-08`):** 8 hallazgos detectados y cerrados al 100% (`H-01` alcance incompleto, `H-02` gold plating WhatsApp, `H-03` enlace RTM caja, `H-04` validación estado en DFD 3.1, `H-05` doble conteo riesgo, `H-06` Gherkin imperativo, `H-07` tipo `precio_final` String→Decimal, `H-08` RNF-01 no cuantificado).
- **Dictamen Quality Gate (Sign-Off):** Cobertura RTM `100%`, Defectos críticos abiertos `0`, Volatilidad `3.2% (< 10%)` → **APROBADO**.

---

## 10. CONCLUSIONES Y RECOMENDACIONES BASE DE INGENIERÍA

1. **Integración Total de Requisitos y Negocio:** Requisitos formalizados bajo ISO/IEC/IEEE 29148:2018 con reglas de negocio auditables.
2. **Coherencia Multiparadigma:** DFD + OMG UML 2.5.1 balanceados y libres de *Gold Plating*.
3. **Precisión en Estimación y Riesgos:** Conteo IFPUG (`84 UFP`) integrado con ISO 16085 y Matriz de Conciliación P80 (`810 h` / `S/ 32,400`).
4. **Garantía SQA:** Trazabilidad de 18 eslabones y 8 observaciones SQA cerradas.
5. **Recomendaciones (atendidas parcialmente en la ampliación siguiente):** Mantener disciplina DoR, calibrar fórmula de cotización y **extender autenticación por roles (RBAC)** *(implementada y verificada en la Sección 15 del presente documento)*.


---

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
