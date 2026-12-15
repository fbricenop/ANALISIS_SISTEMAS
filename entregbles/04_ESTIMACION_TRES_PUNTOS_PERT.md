# 04. ESTIMACIÓN DE TRES PUNTOS (PERT) POR PAQUETE DE TRABAJO
## Proyecto: KOKI-ERP/MES — Mueblería Koki

**Criterio de Rúbrica cubierto:** **Criterio 9** (*Formula estimaciones de tres puntos — optimista, más probable y pesimista — por paquete de trabajo, justificando los valores*).

---

## 1. Fórmulas Aplicadas (Distribución Beta — PERT)
Para cada paquete de trabajo `PT-01` a `PT-12` de la EDT/WBS (`02_EDT_WBS.md`):

- **Tiempo Esperado:** $E = \dfrac{O + 4M + P}{6}$
- **Desviación Estándar:** $\sigma = \dfrac{P - O}{6}$
- **Varianza:** $\sigma^2 = \left(\dfrac{P - O}{6}\right)^2$
- **Desviación Estándar del Proyecto:** $\sigma_{total} = \sqrt{\sum \sigma_i^2}$

---

## 2. Tabla de Estimación PERT por Paquete de Trabajo (en horas-persona)

| ID | Paquete de Trabajo | O (h) | M (h) | P (h) | E (h) | σ (h) | σ² (h²) | Justificación de O / M / P |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **PT-01** | Elicitación, entrevistas y alcance | 8 | 10 | 14 | **10.33** | 1.00 | 1.00 | *O:* dueño disponible en 1 sesión. *M:* 2 visitas/validaciones. *P:* reprogramación por horario comercial. |
| **PT-02** | Especificación SRS y Reglas `RN-KOK` | 12 | 16 | 22 | **16.33** | 1.67 | 2.78 | *O:* requisitos claros a la primera. *M:* 2 iteraciones ISO 29148/25010. *P:* cambios en fórmula de cotización. |
| **PT-03** | Modelado DFD y UML completo | 16 | 22 | 30 | **22.33** | 2.33 | 5.44 | *O:* diagramas base reutilizables. *M:* 20+ diagramas en Draw.io balanceados. *P:* retrabajo por incoherencias entre DFD y secuencia. |
| **PT-04** | Arquitectura, RTM y Planificación (PF/PERT) | 10 | 14 | 20 | **14.33** | 1.67 | 2.78 | *O:* plantilla lista. *M:* trazabilidad 100% + conteo IFPUG. *P:* ajustes múltiples por re-priorización. |
| **PT-05** | Base técnica, dominio TS y `localStorage` | 10 | 14 | 20 | **14.33** | 1.67 | 2.78 | *O:* scaffolding limpio con Astro+React. *M:* tipado estricto y motor `RN-KOK`. *P:* problemas de entorno Node/Windows. |
| **PT-06** | Módulos Cotizador (`RF-001`) y Caja 50% (`RF-002`) | 16 | 22 | 32 | **22.67** | 2.67 | 7.11 | *O:* fórmula estable. *M:* validaciones `RN-KOK-01/02/04` + descuento stock. *P:* cambios en reglas de comprobantes y saldos. |
| **PT-07** | Módulo Taller, Estados `ME-01` y Despiece (`RF-003/04`) | 14 | 18 | 26 | **18.67** | 2.00 | 4.00 | *O:* Kanban simple. *M:* ficha editable e imprimible + 5 columnas. *P:* ajustes de formato de impresión para carpinteros. |
| **PT-08** | Despacho (`RF-005`), Rastreo (`RF-006`) y KPIs (`RF-008`) | 12 | 16 | 22 | **16.33** | 1.67 | 2.78 | *O:* reutilización de componentes. *M:* bloqueo `RN-KOK-05` + vista móvil pública. *P:* correcciones de responsive en pantallas 360px. |
| **PT-09** | Almacén CRUD completo y Retazos (`RF-007`) | 12 | 16 | 24 | **16.67** | 2.00 | 4.00 | *O:* tabla básica. *M:* crear/editar/eliminar/buscar + alertas + `RN-KOK-03`. *P:* depuración de estados sincronizados con Caja. |
| **PT-10** | Seguridad RBAC por rol (`RNF-004`) y QA/Build | 10 | 14 | 20 | **14.33** | 1.67 | 2.78 | *O:* matriz de permisos sin conflictos. *M:* integración en 6 vistas + `astro build`. *P:* permisos cruzados entre Carpintero y Admin. |
| **PT-11** | Gobernanza SCM y Auditoría ISO/IEC 29110 | 8 | 12 | 18 | **12.33** | 1.67 | 2.78 | *O:* evidencias ordenadas. *M:* mapeo `PM`/`SI` y trazabilidad Git. *P:* regularización de brechas documentales detectadas. |
| **PT-12** | Expediente final, demo y sustentación | 6 | 8 | 12 | **8.33** | 1.00 | 1.00 | *O:* 1 ensayo general. *M:* pruebas de demo + guion 4 personas. *P:* fallas de entorno antes de exponer. |
| | **TOTAL DEL PROYECTO** | **134** | **182** | **260** | **187.00** | **6.26** | **39.22** | **$\sigma_{total} = \sqrt{39.22} = 6.26\text{ h}$** |

---

## 3. Análisis Estadístico e Intervalos de Confianza

- **Esfuerzo Esperado ($E_{total}$):** **`187.00 horas-persona`**
- **Desviación Estándar ($\sigma_{total}$):** **`6.26 horas-persona`**
- **Intervalos de confianza:**
  - **68.2% ($E \pm 1\sigma$):** `180.74 h` a `193.26 h`
  - **95.4% ($E \pm 2\sigma$):** `174.48 h` a `199.52 h`
  - **99.7% ($E \pm 3\sigma$):** `168.22 h` a `205.78 h`

### Conversión a Calendario (Equipo de 4 Integrantes)
- Capacidad disponible del equipo académico: **12 horas/semana por integrante** = **48 horas-equipo/semana**.
- **Duración esperada sin contingencia:** $187.00 / 48 = \mathbf{3.90\text{ semanas}}$ (~4 semanas).
- **Paquetes de mayor incertidumbre (mayor $\sigma^2$):**
  1. `PT-06` (Cotizador y Caja 50%, $\sigma^2 = 7.11$): concentra 3 reglas de negocio críticas (`RN-KOK-01`, `02` y `04`).
  2. `PT-03` (Modelado DFD/UML, $\sigma^2 = 5.44$): alto volumen de diagramas interdependientes.
  3. `PT-07` y `PT-09` ($\sigma^2 = 4.00$ cada uno): lógica operativa de despiece e inventario/retazos.

*(Estos paquetes son el foco principal de la gestión de riesgos y reservas de contingencia en `05_PLANIFICACION_Y_RIESGOS.md`.)*
