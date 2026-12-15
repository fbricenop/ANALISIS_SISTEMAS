# 05. EXPEDIENTE INTEGRADO DE PLANIFICACIÓN Y GESTIÓN DE RIESGOS
## Proyecto: KOKI-ERP/MES — Mueblería Koki

**Criterio de Rúbrica cubierto:** **Criterio 10** (*Integra estimaciones y riesgos en un expediente de planificación coherente; explicita supuestos y ajusta escenarios pesimistas*).

---

## 1. Supuestos Explícitos de Planificación
1. **Capacidad del equipo:** 4 integrantes con disponibilidad promedio de **12 horas/semana cada uno** (**48 horas-equipo/semana**).
2. **Alcance congelado para el MVP:** Se cubren los 8 requisitos funcionales (`RF-001`..`RF-008`), las 5 reglas de negocio (`RN-KOK-01`..`05`) y `RNF-004` (RBAC). Quedan fuera de alcance CNC automático y pasarelas internacionales.
3. **Estrategia de desacople de persistencia y SUNAT:** Para eliminar el riesgo de caída de red o bloqueo de servicios externos durante el periodo académico y la exposición, el MVP utiliza `localStorage` con datos semilla y validación fiscal SUNAT simulada (`VALIDADO_MOCK`), preservando la arquitectura por capas para migrar a PostgreSQL/OSE en producción.
4. **Criterio de reserva:** La reserva de contingencia se calcula mediante el **Valor Esperado de Riesgo ($EMV = Probabilidad \times Impacto$)** y se suma a la línea base PERT (`187.00 h`).

---

## 2. Matriz de Riesgos Cuantificada (Integrada con Paquetes WBS)

| ID | Riesgo Identificado | Paquete(s) Afectado(s) | Prob. ($p$) | Impacto ($I$) | Exposición ($EMV = p \times I$) | Nivel | Plan de Mitigación (Preventivo) | Plan de Contingencia (Reactivo) |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :--- | :--- |
| **R-01** | Cambios tardíos del dueño en la fórmula de cotización (`% merma` / `% margen`) | `PT-02`, `PT-06` | 0.40 | 12 h | **4.80 h** | Alto | Aislar la fórmula `RN-KOK-01` en una sola función pura (`calcularCotizacionParametrica`) y hacer los porcentajes editables en UI. | Ajustar únicamente `reglasNegocio.ts` sin tocar vistas ni persistencia. |
| **R-02** | Fallo de conexión a internet/Supabase o credenciales OSE-SUNAT durante desarrollo o demo | `PT-05`, `PT-06`, `PT-12` | 0.50 | 16 h | **8.00 h** | Crítico | **Mitigación ejecutada:** desacoplar la capa de datos usando `localStorage` + datos semilla y mock SUNAT (`RN-KOK-04`). | Usar botón "Demo" de reinicio instantáneo en `Navbar.tsx` sin depender de red externa. |
| **R-03** | Inconsistencias entre diagramas DFD/UML y requisitos ISO 29148 | `PT-03`, `PT-04` | 0.35 | 10 h | **3.50 h** | Medio | Usar `CONTEXTO/guia-diagramas-koki.md` y revisar trazabilidad mediante la Matriz RTM antes de cerrar `LB-02`. | Corregir diagramas afectados antes de pasar a Construcción (`H2`). |
| **R-04** | Conflictos de permisos RBAC entre roles (`Admin`, `Caja`, `Carpintero`, `Transportista`) | `PT-10` | 0.30 | 8 h | **2.40 h** | Medio | Centralizar permisos en `src/domain/permisos.ts` con matriz declarativa única consumida por todas las vistas. | Activar perfil `ADMIN` de respaldo y ajustar matriz en un único archivo. |
| **R-05** | Conflictos de merge o pérdida de avance por commits directos en `main` | `PT-11` | 0.45 | 8 h | **3.60 h** | Alto | Establecer gobernanza SCM (`07_GOBERNANZA_CONFIGURACION_SCM.md`), `.gitignore` estricto y respaldo por tags/líneas base. | Revertir al último tag estable (`LB-XX`) y reintegrar cambios por rama. |
| **R-06** | Sobrecarga académica o indisponibilidad temporal de 1 integrante en semana crítica | `PT-07`, `PT-09` | 0.35 | 12 h | **4.20 h** | Alto | Programación modular por vistas independientes y revisiones cruzadas semanales (conocimiento compartido). | Reasignar paquetes no bloqueantes entre los 3 integrantes activos usando el buffer de Semana 5. |
| | **TOTAL RESERVA DE CONTINGENCIA ($\sum EMV$)** | | | | **26.50 h** | | | |

---

## 3. Integración de Estimaciones y Ajuste de Escenarios Pesimistas

| Escenario de Planificación | Fórmula / Sustento | Esfuerzo Total (h) | Semanas (a 48 h/sem) | Decisión de Gestión |
| :--- | :--- | :---: | :---: | :--- |
| **1. Estimación Puntos de Función (IFPUG)** | `127.33 PF × 1.45 h/PF` | `184.63 h` | 3.85 sem | Referencia paramétrica de validación cruzada. |
| **2. Estimación PERT Base ($E$)** | $\sum E_i$ (12 paquetes) | `187.00 h` | 3.90 sem | Línea base técnica sin contingencia. |
| **3. PERT + Confianza 95% ($E + 2\sigma$)** | `187.00 + 2(6.26)` | `199.52 h` | 4.16 sem | Cubre variabilidad estadística normal. |
| **4. Plan Aprobado (PERT + Reserva $EMV$)** | `187.00 + 26.50` | **`213.50 h`** | **4.45 sem (~5 sem)** | **Presupuesto de tiempo oficial aprobado** (absorbe contingencias). |
| **5. Escenario Pesimista Ajustado (Top-3 Riesgos)** | `187.00 + I(R-02) + I(R-01) + I(R-06)` = `187 + 40` | `227.00 h` | 4.73 sem | Si ocurren los 3 riesgos mayores simultáneamente, se absorbe dentro de las **5 semanas (240 h capacidad máxima)** reduciendo alcance cosmético, sin sacrificar `RF-001`..`008`. |
| **6. Escenario Pesimista Extremo ($\sum P_i$)** | Suma pura de pesimistas PERT | `260.00 h` | 5.42 sem | Improbable estadísticamente ($> 11\sigma$); requeriría recortar `RF-008` a KPIs básicos (decisión ya aplicada en MVP). |

---

## 4. Conclusión del Expediente de Planificación
La integración de **IFPUG (`184.63 h`)**, **PERT (`187.00 h ± 12.52 h`)** y **Reserva de Riesgos (`+26.50 h`)** justifica técnicamente un **cronograma maestro de 5 semanas (240 h de capacidad nominal vs. 213.50 h planificadas)**, dejando un margen de seguridad operativo de `26.50 h` frente a imprevistos reales sin comprometer la calidad del MVP ni la entrega final.
