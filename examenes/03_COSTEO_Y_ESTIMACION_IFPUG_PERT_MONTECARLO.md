# 03. COSTEO Y ESTIMACIÓN TÉCNICA DEL PROYECTO (IFPUG / PERT / MONTE CARLO)
## Sistema Web de Gestión para Mueblería Koki (`KOKI-ERP/MES`)

**Estándares aplicados:** IFPUG FPA (CPM v4.3) · PERT (Distribución Beta) · Simulación Monte Carlo (`P50` / `P80`) · Prevención de Doble Contabilización  
**Parámetros base:** Productividad = **`8 horas-persona / UFP`** · Tarifa = **`S/ 40.00 / hora-persona`**  
**Infografía visual asociada:** `imagenes/03_costeo_ifpug_p50_p80.png`

---

## 1. Conteo de Puntos de Función No Ajustados (IFPUG / UFP)

| ID | Componente Funcional / Transacción | RF / HU | Tipo | DET | RET / FTR | Complejidad | Peso PF | Subtotal UFP |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **F-01** | Registrar Solicitud de Cotización con Foto | RF-01 / HU-01 | **EI** | 6 | 2 | Media | 4 | 4 |
| **F-02** | Responder Cotización con Precio Final | RF-02 / HU-02 | **EI** | 5 | 2 | Media | 4 | 4 |
| **F-03** | Convertir Cotización en Pedido y Orden | RF-03 / HU-03 | **EI** | 8 | 3 | Alta | 6 | 6 |
| **F-04** | Mantenimiento CRUD de Insumo | RF-04 / HU-04 | **EI** | 5 | 1 | Baja | 3 | 3 |
| **F-05** | Registrar Movimiento de Caja Diaria | RF-05 / HU-05 | **EI** | 6 | 2 | Media | 4 | 4 |
| **F-06** | Avanzar Estado de Fabricación en Taller | RF-06 / HU-06 | **EI** | 4 | 2 | Media | 4 | 4 |
| **F-07** | Generar Resumen Diario de Caja | RF-05 / HU-05 | **EO** | 7 | 2 | Media | 5 | 5 |
| **F-08** | Emitir Orden de Producción para Taller | RF-03 / HU-03 | **EO** | 9 | 3 | Alta | 7 | 7 |
| **F-09** | Consultar Inventario con Semáforo | RF-04 / HU-04 | **EQ** | 5 | 1 | Baja | 3 | 3 |
| **F-10** | Consultar Pedido por Código UUID | RF-07 / HU-07 | **EQ** | 6 | 2 | Media | 4 | 4 |
| **D-01** | Archivo Lógico `SolicitudCotizacion` | RF-01 / HU-01 | **ILF** | 10 | 1 | Baja | 7 | 7 |
| **D-02** | Archivo Lógico `Pedido` | RF-03 / HU-03 | **ILF** | 8 | 1 | Baja | 7 | 7 |
| **D-03** | Archivo Lógico `OrdenProduccion` | RF-03 / HU-03 | **ILF** | 6 | 1 | Baja | 7 | 7 |
| **D-04** | Archivo Lógico `Insumo` | RF-04 / HU-04 | **ILF** | 7 | 1 | Baja | 7 | 7 |
| **D-05** | Archivo Lógico `MovimientoCaja` | RF-05 / HU-05 | **ILF** | 8 | 1 | Baja | 7 | 7 |
| **E-01** | Servicio Externo Almacenamiento Storage | RF-01 / HU-01 | **EIF** | 3 | 1 | Baja | 5 | 5 |
| | **TOTAL TAMAÑO FUNCIONAL (SWMU KOKI)** | **7 RF / 7 HU** | **16 elem.** | — | — | — | — | **84 UFP** |

**Resumen por tipo IFPUG:** `6 EI (25 UFP)` + `2 EO (12 UFP)` + `2 EQ (7 UFP)` + `5 ILF (35 UFP)` + `1 EIF (5 UFP)` = **`84 UFP`**.

---

## 2. Conversión a Esfuerzo (PERT y Simulación Monte Carlo P50 / P80)

- **Esfuerzo Base Nominal (P50):** $84\text{ UFP} \times 8\text{ h/UFP} = \mathbf{672\text{ horas-persona}}$ (`S/ 26,880.00`).
- **Distribución del Esfuerzo Base por Fases:**
  - Análisis y Requisitos (15%): `100.8 h` (`S/ 4,032.00`)
  - Diseño y Arquitectura (15%): `100.8 h` (`S/ 4,032.00`)
  - Construcción y Codificación (45%): `302.4 h` (`S/ 12,096.00`)
  - Pruebas y Calidad SQA (25%): `168.0 h` (`S/ 6,720.00`)
- **Estimación de Tres Puntos (PERT):**
  - Optimista ($O$): `571 h` · Más Probable ($M$): `672 h` · Pesimista ($P$): `907 h`
  - Media PERT: $T_E = \dfrac{571 + 4(672) + 907}{6} = \mathbf{694.3\text{ horas-persona}}$ (`S/ 27,772.00`)
- **Compromiso Probabilístico Monte Carlo (Percentil P80):** **`810 horas-persona`** (`S/ 32,400.00`, 80% de confianza).

---

## 3. Matriz de Costeo por Historia de Usuario Seleccionada (P50 vs. P80)

Cada historia integra su esfuerzo base P50 (`UFP × 8 h`), sus horas de **mitigación preventiva** (riesgos con $ER \ge 12$, total `+54 h`) y su asignación proporcional de **reserva de contingencia Monte Carlo P80** (`+84 h`, equivalente a `1.00 h/UFP`):

| ID HU | Historia de Usuario (Módulo) | UFP | Esfuerzo P50 (h) | Costo P50 (S/) | Mitigación Riesgos (h) | Reserva P80 (h) | Esfuerzo P80 (h) | Costo P80 (S/) |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **HU-01** | Registro Solicitud con Foto (`RF-01`) | 16 | 128 h | S/ 5,120.00 | +16 h *(RT-01)* | +16 h | **160 h** | **S/ 6,400.00** |
| **HU-02** | Cotización Humana y Sugerida (`RF-02`) | 4 | 32 h | S/ 1,280.00 | +20 h *(RT-03, RG-01)* | +4 h | **56 h** | **S/ 2,240.00** |
| **HU-03** | Conversión Pedido + Orden + UUID (`RF-03`) | 27 | 216 h | S/ 8,640.00 | +0 h | +27 h | **243 h** | **S/ 9,720.00** |
| **HU-04** | Inventario CRUD y Semáforo (`RF-04`) | 13 | 104 h | S/ 4,160.00 | +8 h *(RT-02)* | +13 h | **125 h** | **S/ 5,000.00** |
| **HU-05** | Monitoreo de Caja Diaria (`RF-05`) | 16 | 128 h | S/ 5,120.00 | +0 h | +16 h | **144 h** | **S/ 5,760.00** |
| **HU-06** | Tablero Kanban de Taller (`RF-06`) | 4 | 32 h | S/ 1,280.00 | +10 h *(RE-01)* | +4 h | **46 h** | **S/ 1,840.00** |
| **HU-07** | Portal Público de Rastreo (`RF-07`) | 4 | 32 h | S/ 1,280.00 | +0 h | +4 h | **36 h** | **S/ 1,440.00** |
| **TOTAL** | **7 Historias Seleccionadas (34 SP)** | **84** | **672 h** | **S/ 26,880.00** | **+54 h** | **+84 h** | **810 h** | **S/ 32,400.00** |

---

## 4. Desglose Consolidado del Presupuesto (Prevención de Doble Contabilización)

| Capa del Presupuesto | Horas-Persona | Porcentaje | Monto (a S/ 40/h) | Regla de Control Financiero |
| :--- | :---: | :---: | :---: | :--- |
| **1. Esfuerzo Base Nominal (P50)** | 672 h | 83.0% | S/ 26,880.00 | Cubre 100% de WBS 1.1 a 1.7 (análisis, diseño, código y QA base). |
| **2. Mitigaciones Proactivas ($ER \ge 12$)** | +54 h | 6.7% | S/ 2,160.00 | Tareas preventivas **no incluidas** en WBS base (`RT-01/02/03`, `RG-01`, `RE-01`). |
| **3. Reserva de Contingencia (P80)** | +84 h | 10.3% | S/ 3,360.00 | Fondo probabilístico Monte Carlo exclusivo para *triggers* y riesgos residuales. |
| **PRESUPUESTO TOTAL INTEGRADO (P80)** | **810 h** | **100.0%** | **S/ 32,400.00** | **Cero doble contabilización (verificado en `OBS-07`).** |
