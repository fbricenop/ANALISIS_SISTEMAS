# 03. ESTIMACIÓN DEL SOFTWARE POR PUNTOS DE FUNCIÓN (IFPUG)
## Proyecto: KOKI-ERP/MES — Mueblería Koki

**Criterio de Rúbrica cubierto:** **Criterio 8** (*Aplica puntos de función al subconjunto de requisitos priorizado y sustenta el conteo y sus supuestos*).

---

## 1. Alcance del Conteo y Supuestos Metodológicos
- **Estándar aplicado:** IFPUG Function Point Counting Practices Manual (CPM v4.3).
- **Tipo de conteo:** Proyecto de desarrollo nuevo (MVP funcional cubriendo el subconjunto priorizado `RF-001` a `RF-008` de `ESQUEMA_MAESTRO_KOKI.md`).
- **Frontera de la aplicación:** Sistema Web `KOKI-ERP/MES`. Son externos a la frontera los actores humanos (Vendedor, Cajera, Carpintero, Transportista, Dueño, Cliente) y el servicio externo **SUNAT/OSE** (simulado en el MVP con interfaz lista para producción).
- **Supuestos de complejidad:**
  - Las entidades de negocio se agrupan en **6 ILF** cohesionados según el Diagrama de Clases.
  - Los cálculos paramétricos (`RN-KOK-01`), alertas derivadas y reportes KPI se clasifican como **EO** (porque aplican fórmulas/reglas derivadas), mientras que las búsquedas directas sin transformación matemática compleja se clasifican como **EQ**.

---

## 2. Conteo de Funciones de Datos (ILF y EIF)

| ID | Nombre de la Función de Datos | Tipo | RET | DET (aprox.) | Complejidad | Peso IFPUG | Sustento |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **ILF-01** | Clientes y Usuarios/Roles (RBAC) | ILF | 2 | 10 | Baja | **7** | Mantenido internamente; almacena DNI/RUC, contacto y perfil RBAC (`RNF-004`). |
| **ILF-02** | Cotizaciones y Parámetros de Cálculo | ILF | 2 | 15 | Baja | **7** | Almacena medidas, planchas, merma, herrajes, margen y precio (`RF-001`). |
| **ILF-03** | Pedidos e Historial de Estados (`ME-01`) | ILF | 2 | 18 | Baja | **7** | Controla ciclo de vida completo y trazabilidad por responsable (`RF-004`). |
| **ILF-04** | Pagos y Comprobantes Electrónicos | ILF | 1 | 10 | Baja | **7** | Anticipos 50%, saldos finales, medio de pago y serie Boleta/Factura (`RF-002`). |
| **ILF-05** | Órdenes de Trabajo y Piezas de Despiece | ILF | 2 | 14 | Baja | **7** | Medidas de corte, cantidad y canteado por pieza (`RF-003`). |
| **ILF-06** | Insumos de Almacén y Retazos | ILF | 2 | 14 | Baja | **7** | Stock actual, mínimo, costo y retazos clasificados `RN-KOK-03` (`RF-007`). |
| **EIF-01** | Servicio de Validación Fiscal SUNAT/OSE | EIF | 1 | 8 | Baja | **5** | Referenciado externamente para validación RUC/DNI y CDR (`RN-KOK-04`). |
| | **Subtotal Funciones de Datos** | | | | | **47 UFP** | **6 ILF (42) + 1 EIF (5)** |

---

## 3. Conteo de Funciones Transaccionales (EI, EO y EQ)

### 3.1. Entradas Externas (EI)
| ID | Transacción | RF | FTR | DET | Complejidad | Peso |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| **EI-01** | Registrar cotización paramétrica | RF-001 | 2 | 14 | Media | **4** |
| **EI-02** | Registrar anticipo ≥ 50%, convertir a pedido, crear OT y descontar stock | RF-002/03/07 | 4 | 14 | Alta | **6** |
| **EI-03** | Registrar pago de saldo final | RF-002 | 2 | 8 | Baja | **3** |
| **EI-04** | Añadir / eliminar pieza en ficha de despiece | RF-003 | 2 | 7 | Baja | **3** |
| **EI-05** | Actualizar estado de fabricación en taller | RF-004 | 2 | 6 | Baja | **3** |
| **EI-06** | Registrar salida a ruta y confirmación de entrega (`RN-KOK-05`) | RF-005 | 2 | 8 | Baja | **3** |
| **EI-07** | Crear / editar / eliminar insumo del catálogo (CRUD) | RF-007 | 1 | 8 | Baja | **3** |
| **EI-08** | Ajustar stock rápido (`+`/`-`) de insumo | RF-007 | 1 | 4 | Baja | **3** |
| **EI-09** | Registrar retazo y clasificar automáticamente (`RN-KOK-03`) | RF-007 | 2 | 6 | Baja | **3** |
| | **Subtotal EI** | | | | | **31 UFP** |

### 3.2. Salidas Externas (EO)
| ID | Transacción | RF | FTR | DET | Complejidad | Peso |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| **EO-01** | Cálculo en tiempo real de presupuesto paramétrico (`RN-KOK-01`) | RF-001 | 2 | 15 | Media | **5** |
| **EO-02** | Emisión de comprobante electrónico (Boleta/Factura + CDR mock) | RF-002 | 3 | 12 | Media | **5** |
| **EO-03** | Ficha Técnica de Despiece imprimible | RF-003 | 2 | 12 | Media | **5** |
| **EO-04** | Hoja de Ruta con volumen cúbico consolidado (`m³`) | RF-005 | 2 | 10 | Media | **5** |
| **EO-05** | Panel de alertas de stock crítico (`stockActual ≤ stockMinimo`) | RF-007 | 1 | 8 | Baja | **4** |
| **EO-06** | Dashboard gerencial de KPIs (ingresos, por cobrar, activos, alertas) | RF-008 | 3 | 10 | Media | **5** |
| | **Subtotal EO** | | | | | **29 UFP** |

### 3.3. Consultas Externas (EQ)
| ID | Transacción | RF | FTR | DET | Complejidad | Peso |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| **EQ-01** | Consulta pública de estado de pedido por código o DNI/RUC | RF-006 | 2 | 8 | Baja | **3** |
| **EQ-02** | Listado de cotizaciones y pedidos pendientes en Caja | RF-001/02 | 2 | 10 | Baja | **3** |
| **EQ-03** | Tablero Kanban de órdenes activas en Taller | RF-004 | 2 | 10 | Baja | **3** |
| **EQ-04** | Búsqueda y filtrado por categoría en catálogo de insumos | RF-007 | 1 | 8 | Baja | **3** |
| | **Subtotal EQ** | | | | | **12 UFP** |

---

## 4. Resumen de Puntos de Función Sin Ajustar (UFP)

| Componente | Cantidad | Total UFP | % Participación |
| :--- | :---: | :---: | :---: |
| **ILF** (Archivos Lógicos Internos) | 6 | 42 | 35.3% |
| **EIF** (Archivos de Interfaz Externa) | 1 | 5 | 4.2% |
| **EI** (Entradas Externas) | 9 | 31 | 26.1% |
| **EO** (Salidas Externas) | 6 | 29 | 24.4% |
| **EQ** (Consultas Externas) | 4 | 12 | 10.1% |
| **TOTAL UFP** | **26** | **119 UFP** | **100.0%** |

---

## 5. Factor de Ajuste de Valor (VAF — 14 GSC)

| # | Característica General del Sistema (GSC) | Grado (0–5) | Justificación en KOKI-ERP/MES |
| :---: | :--- | :---: | :--- |
| 1 | Comunicación de datos | 3 | Aplicación web + interfaz con servicio fiscal SUNAT/OSE. |
| 2 | Procesamiento distribuido | 2 | Lógica de cálculo/UI en navegador cliente + persistencia desacoplada. |
| 3 | Rendimiento | 3 | Umbrales explícitos `RNF-001` ($\le 1.5\text{ s}$) y `RNF-002` ($\le 350\text{ KB}$). |
| 4 | Configuración fuertemente usada | 2 | Operación desde smartphones de gama media en taller y reparto. |
| 5 | Tasa de transacciones | 2 | Hasta 50 sesiones concurrentes en horario comercial. |
| 6 | Entrada de datos en línea | 4 | 100% de operaciones registradas interactivamente en formularios web. |
| 7 | Eficiencia del usuario final | 4 | Diseño *mobile-first* (`RNF-005`), cálculos en vivo y semáforos visuales. |
| 8 | Actualización en línea | 4 | Descuento de inventario y transiciones de estado en tiempo real. |
| 9 | Procesamiento complejo | 3 | Reglas `RN-KOK-01` a `RN-KOK-05` con validaciones y máquina de estados. |
| 10 | Reusabilidad | 3 | Motor de reglas (`reglasNegocio.ts`) y RBAC (`permisos.ts`) reutilizables. |
| 11 | Facilidad de instalación | 3 | Acceso vía navegador web sin instalación nativa en clientes. |
| 12 | Facilidad operativa | 3 | Datos semilla, reinicio rápido y alertas automáticas de stock. |
| 13 | Múltiples sitios | 2 | Operación distribuida en tienda/caja, taller y ruta de despacho. |
| 14 | Facilidad de cambio | 4 | Arquitectura en capas desacopladas (`RNF-007`) lista para migrar a PostgreSQL. |
| | **Total Grado de Influencia (TDI)** | **42** | |

$$VAF = 0.65 + (0.01 \times TDI) = 0.65 + (0.01 \times 42) = 1.07$$

$$AFP = UFP \times VAF = 119 \times 1.07 = \mathbf{127.33\text{ PF}}$$

---

## 6. Conversión a Esfuerzo y Validación Cruzada con PERT
- **Supuesto de productividad:** `1.45 horas-persona / PF` (equipo de 4 estudiantes de ingeniería con stack productivo Astro + React + TypeScript + Tailwind y persistencia `localStorage` en fase MVP).
- **Esfuerzo estimado por Puntos de Función:**

$$Esfuerzo_{PF} = 127.33\text{ PF} \times 1.45\text{ h/PF} = \mathbf{184.63\text{ horas-persona}}$$

- **Triangulación con PERT (`04_ESTIMACION_TRES_PUNTOS_PERT.md`):**  
  PERT arroja **`187.00 horas-persona`**. La desviación entre ambos métodos es de apenas **`1.27%` (`2.37 h`)**, confirmando consistencia y solidez técnica en la estimación del proyecto.
