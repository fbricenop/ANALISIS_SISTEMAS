# 06. CRONOGRAMA MAESTRO Y BACKLOG REFINEMENT
## Proyecto: KOKI-ERP/MES — Mueblería Koki

**Criterio de Rúbrica cubierto:** **Criterio 11** (*Demuestra el uso del backlog refinement para ordenar y dar seguimiento al trabajo del proyecto*).

---

## 1. Definición de Listo (DoR) y Definición de Terminado (DoD)
Para gobernar el flujo de historias de usuario en cada *Sprint*:
- **DoR (Definition of Ready):** Historia redactada con formato `Como [rol] quiero [acción] para [valor]`, trazada a un `RF-XXX` y `RN-KOK-XX`, criterios de aceptación claros y estimada en Story Points (Fibonacci).
- **DoD (Definition of Done):** Código tipado en TypeScript sin errores, persistencia funcional en `localStorage`, reglas `RN-KOK` y `RNF-004` (RBAC) verificadas, compilación exitosa (`astro build`) y commit registrado en GitHub.

---

## 2. Product Backlog Priorizado (Método MoSCoW + Valor/Riesgo)

| ID HU | Historia de Usuario | Trazabilidad | Prioridad | Story Points | Sprint | Estado |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| **HU-01** | Como vendedor quiero calcular precios en vivo con planchas, merma, herrajes, mano de obra y margen para cotizar en segundos. | `RF-001`, `RN-KOK-01` | Must | 8 | Sprint 1 | Hecho |
| **HU-02** | Como cajera quiero validar anticipo ≥ 50% y DNI/RUC para emitir comprobante y habilitar la Orden de Trabajo. | `RF-002`, `RN-KOK-02`, `RN-KOK-04` | Must | 13 | Sprint 1 | Hecho |
| **HU-03** | Como carpintero quiero visualizar, editar e imprimir la ficha técnica de despiece y avanzar estados del pedido. | `RF-003`, `RF-004` | Must | 8 | Sprint 2 | Hecho |
| **HU-04** | Como transportista quiero ver la hoja de ruta con volumen `m³` y validar saldo `0` antes de entregar el mueble. | `RF-005`, `RN-KOK-05` | Must | 5 | Sprint 2 | Hecho |
| **HU-05** | Como cliente quiero consultar el avance de mi pedido por código o DNI sin llamar al vendedor. | `RF-006` | Should | 5 | Sprint 2 | Hecho |
| **HU-06** | Como administrador quiero gestionar (CRUD) insumos con alertas de stock mínimo y clasificar retazos `> 0.50×0.50m`. | `RF-007`, `RN-KOK-03` | Must | 8 | Sprint 3 | Hecho |
| **HU-07** | Como administrador quiero que cada rol tenga acceso solo a sus acciones permitidas en la interfaz. | `RNF-004` (RBAC) | Must | 8 | Sprint 3 | Hecho |
| **HU-08** | Como dueño quiero visualizar KPIs consolidados de ingresos, cuentas por cobrar y alertas críticas. | `RF-008` | Should | 3 | Sprint 3 | Hecho |
| **HU-09** | Como dueño quiero exportar reportes históricos en CSV y conectar OSE SUNAT real en producción. | `RF-008`, `RN-KOK-04` | Could (v2) | 8 | Backlog v2 | Pendiente v2 |

---

## 3. Evidencia de Sesiones de Backlog Refinement

### Sesión de Refinement #1 (Fin de Semana 2 — Pre-Construcción)
- **Participantes:** Integrantes 1, 2, 3 y 4.
- **Decisiones registradas:**
  1. **Descomposición de `HU-02` (Caja):** inicialmente se estimó en 20 SP por incluir conexión real a Supabase y SUNAT. Se refinó separando la conexión real de OSE a `HU-09` (Backlog v2) y priorizando la validación exacta de `RN-KOK-02` (≥ 50%) y `RN-KOK-04` (DNI/RUC) en `HU-02` (13 SP).
  2. **Cambio de persistencia del MVP:** al revisar el molde de referencia (`ESQUELETO_Ver_PIERO`), se decidió no depender de Supabase en el MVP para eliminar el riesgo `R-02` y usar `localStorage` con datos semilla (`seed.ts`).
  3. **Criterio de aceptación añadido a `HU-01`:** mostrar el anticipo mínimo del 50% en la tarjeta de resumen en tiempo real.

### Sesión de Refinement #2 (Fin de Semana 3 — Mitad de Construcción)
- **Participantes:** Integrantes 1, 2, 3 y 4.
- **Decisiones registradas:**
  1. **Priorización de `HU-07` (RBAC real):** originalmente el selector de usuario solo cambiaba el nombre del responsable en el historial. En refinement se elevó `HU-07` a prioridad **Must** para evidenciar `RNF-004` con bloqueo real de botones e íconos de candado en la navegación.
  2. **Ampliación de `HU-06` (Almacén) a CRUD completo:** se incorporaron búsqueda, filtro por categoría, edición y eliminación de insumos, además de eliminación de piezas en `HU-03` (despiece), cerrando las brechas detectadas frente a la rúbrica.
  3. **Verificación de `HU-04` (Despacho):** se añadió el botón *"Cobrar saldo contra entrega"* directamente en `/despacho` para demostrar el flujo de `RN-KOK-05` (primero bloquea entrega con saldo pendiente, luego cobra y libera la entrega).

---

## 4. Cronograma Maestro (5 Semanas — 48 h/semana)

```mermaid
flowchart LR
    S1["Semana 1 (Incepción)<br/>PT-01, PT-02<br/>Hito H1 (LCO) · LB-01"] --> S2["Semana 2 (Elaboración)<br/>PT-03, PT-04 + Refin. #1<br/>Hito H2 (LCA) · LB-02"]
    S2 --> S3["Semana 3 (Sprint 1)<br/>PT-05, PT-06 (HU-01/02)<br/>Hito H3 + Refin. #2"]
    S3 --> S4["Semana 4 (Sprints 2-3)<br/>PT-07..PT-10 (HU-03..08)<br/>Hito H5 (IOC) · LB-03"]
    S4 --> S5["Semana 5 (Transición)<br/>PT-11, PT-12 + ISO 29110<br/>Hito H6 (PR) · LB-04"]
```

| Semana | Fase RUP | Paquetes / Historias | Horas Planif. | Hito / Revisión |
| :---: | :--- | :--- | :---: | :--- |
| **Semana 1** | Incepción | `PT-01`, `PT-02` | 26.66 h | **H1 (LCO)** — Aprobación SRS |
| **Semana 2** | Elaboración | `PT-03`, `PT-04` + *Refinement #1* | 36.66 h | **H2 (LCA)** — Aprobación UML/PF/PERT |
| **Semana 3** | Construcción (Sprint 1) | `PT-05`, `PT-06` (`HU-01`, `HU-02`) + *Refinement #2* | 37.00 h | **H3** — Demo Flujo Comercial |
| **Semana 4** | Construcción (Sprints 2–3) | `PT-07`, `PT-08`, `PT-09`, `PT-10` (`HU-03`..`HU-08`) | 66.00 h* | **H5 (IOC)** — MVP Compilado (`LB-03`) |
| **Semana 5** | Transición y Cierre | `PT-11`, `PT-12` + Contingencia (`26.50 h`) | 47.16 h | **H6 (PR)** — Auditoría ISO 29110 y Expo |

*\*Nota: En Semana 4 el trabajo paralelo entre los 4 integrantes (hasta 48 h base + 18 h de refuerzo pre-entrega) se absorbe dentro de la reserva total de 213.50 h en 5 semanas.*
