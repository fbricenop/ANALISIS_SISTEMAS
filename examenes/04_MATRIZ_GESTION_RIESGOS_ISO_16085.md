# 04. MATRIZ DE GESTIÓN DE RIESGOS Y TRATAMIENTO (ISO/IEC/IEEE 16085:2021)
## Sistema Web de Gestión para Mueblería Koki (`KOKI-ERP/MES`)

**Estándares aplicados:** ISO/IEC/IEEE 16085:2021 · Matriz de Exposición `5×5` · Umbral Obligatorio **`ER ≥ 12`** · Matriz de Conciliación P50/P80  
**Infografía visual asociada:** `imagenes/04_matriz_riesgos_iso16085.png`

---

## 1. Registro Completo de 12 Riesgos y Evaluación `5×5` ($ER = P \times I$)

Escalas: Probabilidad $P \in [1..5]$ · Impacto $I \in [1..5]$ · Zonas: **Roja (`16–25`)**, **Naranja (`12–15`)**, **Amarilla (`6–11`)**, **Verde (`1–5`)**.

| ID | Cat. | Redacción Formal del Riesgo (Causa → Evento → Consecuencia) | P | I | ER | Nivel | Decisión de Tratamiento |
| :---: | :---: | :--- | :-: | :-: | :-: | :---: | :--- |
| **RT-01** | Técnico | Falta de pruebas de carga en imágenes → falla de subida en red móvil → solicitudes bloqueadas. | 4 | 4 | **16** | **Roja** | Mitigación Proactiva Obligatoria |
| **RT-02** | Técnico | Consultas SQL sin índices en inventario → cálculo lento del semáforo → supera umbral $1.5\text{ s}$. | 3 | 4 | **12** | **Naranja** | Mitigación Proactiva Obligatoria |
| **RT-03** | Técnico | Validación insuficiente en cotizador → registro de precios en cero/negativos → pérdidas financieras. | 3 | 5 | **15** | **Naranja** | Mitigación Proactiva Obligatoria |
| **RT-04** | Técnico | Ausencia de RBAC en MVP → usuarios no autorizados alteran caja o stock → fuga de integridad. | 2 | 5 | **10** | Amarilla | Control Especial Seguridad *(resuelto en MVP)* |
| **RG-01** | Gestión | Retrasos de la dueña calibrando fórmulas → demora en aprobación del cotizador → atraso UAT. | 4 | 3 | **12** | **Naranja** | Mitigación Proactiva Obligatoria |
| **RG-02** | Gestión | Estimaciones no validadas en taller → vistas Kanban exceden esfuerzo → desvío de Sprint. | 3 | 3 | **9** | Amarilla | Monitoreo y Revisión Semanal |
| **RG-03** | Gestión | Cambios de alcance no controlados (SUNAT real) → *Scope Creep* → desborde de cronograma. | 4 | 4 | **16** | **Roja** | Control de Cambios CCB Obligatorio |
| **RG-04** | Gestión | Falta de sincronización diaria → bloqueos entre frontend y backend → retraso de integración. | 3 | 3 | **9** | Amarilla | Monitoreo (Daily Scrum 15 min) |
| **RE-01** | Externo | Señal móvil inestable en taller → desconexiones del tablero Kanban → pérdida de actualizaciones. | 4 | 3 | **12** | **Naranja** | Mitigación Proactiva Obligatoria |
| **RE-02** | Externo | Demora en entrega de fotos previas → catálogo inicial incompleto → menor demostrabilidad. | 2 | 2 | **4** | Verde | Aceptar y Monitorear |
| **RE-03** | Externo | Cortes imprevistos de energía en Tacna → apagado de PC de caja → pérdida de sesión local. | 2 | 4 | **8** | Amarilla | Contingencia operativa (UPS / móvil) |
| **RE-04** | Externo | Alza brusca de planchas de melamina → cotizaciones antiguas desactualizadas → erosión margen. | 3 | 3 | **9** | Amarilla | Validez máxima de 15 días (`ME-01`) |

---

## 2. Planes de Tratamiento Detallados para Riesgos con Umbral `ER ≥ 12`

| ID (ER) | Plan de Mitigación Proactivo (Preventivo) | Plan de Contingencia Reactivo (Correctivo) | Disparador (*Trigger* Observable) | Responsable | Horas Prev. |
| :---: | :--- | :--- | :--- | :--- | :---: |
| **RT-01** (`16`) | Compresión automática de imágenes en cliente (máx. 1080p y $\le 2\text{ MB}$) antes de enviar al almacenamiento. | Guardar la imagen en caché local (*IndexedDB* / `localStorage`) y reintentar envío automático al recuperar señal. | Tasa de errores HTTP 500/504 en carga de fotos $> 2\%$. | Frontend Dev (`DEV-2`) | **16 h** |
| **RG-03** (`16`) | Aplicar puerta **DoR** estricta y evaluar todo cambio mediante **CCB** con política de *Trueque de Alcance*. | Congelar backlog del Sprint activo y derivar funciones nuevas (ej. OSE SUNAT real) a Backlog v2. | Cualquier solicitud verbal no contemplada en WBS 100%. | Scrum Master / PM | **0 h*** *(en gestión)* |
| **RT-03** (`15`) | Implementar validaciones en dominio (`precio > 0`, `Decimal(10,2)`) y pruebas de borde BDD (`Scenario Outline`). | Bloquear conversión a pedido y notificar alerta al dueño si se detecta monto atípico `< S/ 100`. | Intento de registro de cotización con valor $\le 0$ en QA/producción. | Backend / Core Dev (`DEV-1`) | **10 h** |
| **RT-02** (`12`) | Crear índices compuestos en `insumos(activo, stock_actual)` y paginación eficiente en consultas de catálogo. | Activar caché temporal de lectura en cliente y optimizar consulta de semáforo por lotes. | Percentil $P_{95}$ de respuesta en `/inventario` $> 1.5\text{ s}$. | Backend / DB Dev (`DEV-1`) | **8 h** |
| **RG-01** (`12`) | Realizar 2 talleres tempranos de calibración con la dueña y parametrizar `% merma` y `% margen` en UI. | Usar parámetros estándar del sector (10% merma, 30% margen) como línea base editable hasta validación final. | Ausencia de aprobación de fórmula tras Día 7 (Fin Elaboración). | Analista BA / PO | **10 h** |
| **RE-01** (`12`) | Implementar modo resiliente offline-first (`localStorage` + cola de sincronización) para el panel de taller. | Operar en modo local con respaldo exportable y sincronizar cambios al reconectar red móvil/Wi-Fi. | Pérdida de conectividad $> 3$ veces por jornada en taller. | Frontend Dev (`DEV-2`) | **10 h** |
| | **TOTAL HORAS DE MITIGACIÓN PROACTIVA ASIGNADAS** | | | | **54 h** |

*\*Nota: La gobernanza CCB de `RG-03` forma parte del esfuerzo de gestión dentro de WBS base para evitar doble conteo; las 54 h corresponden estrictamente a tareas técnicas/talleres adicionales no incluidos en WBS base.*

---

## 3. Matriz de Conciliación: Riesgos vs. Esfuerzo (Cero Doble Contabilización)

| Categoría de Esfuerzo | Horas-Persona | Costo (S/ 40/h) | Justificación de No Duplicidad |
| :--- | :---: | :---: | :--- |
| **Esfuerzo Base WBS (P50)** | 672 h | S/ 26,880.00 | Desarrollo nominal de `HU-01`..`HU-07` (`84 UFP × 8 h/UFP`). |
| **Mitigaciones Proactivas (`ER ≥ 12`)** | +54 h | S/ 2,160.00 | Suma exacta de `RT-01 (16h) + RT-02 (8h) + RT-03 (10h) + RG-01 (10h) + RE-01 (10h)`. |
| **Reserva de Contingencia Monte Carlo (P80)** | +84 h | S/ 3,360.00 | Buffer estadístico que absorbe riesgos residuales (`ER < 12`) y activación de contingencias. |
| **COMPROMISO TOTAL INTEGRADO (P80)** | **810 h** | **S/ 32,400.00** | **Conciliado al 100% con `03_COSTEO_Y_ESTIMACION_IFPUG_PERT_MONTECARLO.md`.** |
