# 01. FICHAS DE HISTORIAS DE USUARIO (INVEST) Y CRITERIOS DE ACEPTACIÓN (BDD GHERKIN)
## Sistema Web de Gestión para Mueblería Koki (`KOKI-ERP/MES`)

**Estándares aplicados:** ISO/IEC/IEEE 29148:2018 · ISO/IEC 25010:2023 · Criterios **INVEST** · **BDD Gherkin** (*Living Requirements*)  
**Infografía visual asociada:** `imagenes/01_invest_bdd_koki.png`

---

## 1. Matriz Resumen de Evaluación INVEST (Product Backlog MVP)

| ID HU | RF / RN | Título de Historia | I | N | V | E | S | T | Story Points | Prioridad |
| :---: | :---: | :--- | :-: | :-: | :-: | :-: | :-: | :-: | :---: | :---: |
| **HU-01** | RF-01 / RN-01 | Registro de Solicitud de Cotización con Foto Obligatoria | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | **5 SP** | Alta (Must) |
| **HU-02** | RF-02 / RN-03 | Cotización Humana con Precio Sugerido y Nota Técnica | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | **3 SP** | Alta (Must) |
| **HU-03** | RF-03 / RN-02 | Conversión de Cotización a Pedido, Orden de Taller y UUID | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | **8 SP** | Alta (Must) |
| **HU-04** | RF-04 / RN-04 | Mantenimiento CRUD de Inventario y Semáforo de Stock | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | **5 SP** | Alta (Must) |
| **HU-05** | RF-05 / RN-05..08 | Registro y Arqueo Diario de Movimientos de Caja | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | **5 SP** | Alta (Must) |
| **HU-06** | RF-06 / RN-07 | Tablero Kanban de Taller y Transición Lineal de Estados | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | **5 SP** | Alta (Must) |
| **HU-07** | RF-07 | Portal Público de Rastreo de Pedido por Código UUID | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | **3 SP** | Media (Should) |
| **TOTAL** | **7 RF / 8 RN** | **Alcance Funcional del MVP Mueblería Koki** | | | | | | | **34 SP** | |

---

## 2. Fichas Detalladas de Historias de Usuario (Módulos Core del MVP)

### FICHA HU-01 — Registro de Solicitud de Cotización con Imagen Obligatoria
- **ID / Trazabilidad:** `HU-01` → `RF-01`, `RN-01`, `N-002`, `N-003`
- **Enunciado INVEST:** *Como **vendedor de tienda**, quiero **registrar una solicitud de cotización ingresando tipo de mueble, color de melamina, medidas e imagen referencial obligatoria**, para **que el cotizador humano disponga de información completa sin repreguntas ni demoras**.*
- **Estimación:** `5 Story Points` · **Métrica ISO 25010:** tiempo de registro $\le 1.5\text{ s}$; peso de imagen comprimida $\le 2\text{ MB}$.
- **Evaluación INVEST:**
  - **I (Independiente):** No requiere módulos de caja ni taller para registrarse.
  - **N (Negociable):** Campos opcionales de observación ajustables con el dueño.
  - **V (Valioso):** Elimina solicitudes incompletas por WhatsApp (`N-003`).
  - **E (Estimable):** Acotada a `16 UFP` (`EI + ILF + EIF`).
  - **S (Small):** Completada en 1 Sprint semanal.
  - **T (Testable):** Verificable mediante escenarios BDD positivos y de borde.

```gherkin
Feature: Registro de Solicitud de Cotización con Imagen Referencial (RF-01 / RN-01)
  Como vendedor de tienda
  Quiero registrar una solicitud de cotización con especificaciones e imagen obligatoria
  Para enviarla a la cola del cotizador humano sin información incompleta

  Scenario: Registro exitoso con todos los campos obligatorios e imagen válida
    Given que el vendedor se encuentra autenticado en el módulo de solicitudes
    And el servicio de almacenamiento de imágenes se encuentra disponible
    When registra la solicitud de "Escritorio Ejecutivo", color "Melamina Cedro" y dimensiones "150x75x60 cm"
    And adjunta el archivo de imagen referencial "escritorio_cedro.jpg" de 1.8 MB
    Then el sistema almacena la imagen en el repositorio "referencias-muebles"
    And persiste la solicitud en estado "PENDIENTE" en menos de 1.5 segundos
    And confirma el registro asignando un código único de solicitud

  Scenario Outline: Rechazo de solicitud por incumplimiento de RN-01 o archivo inválido
    Given que el vendedor intenta registrar una solicitud para "<tipo_mueble>"
    When adjunta el archivo "<archivo>" con tamaño "<tamano_mb>" MB
    Then el sistema rechaza el registro de la solicitud
    And muestra el mensaje de validación "<mensaje_error>"
    And no crea ningún registro en la cola de cotizaciones

    Examples:
      | tipo_mueble      | archivo             | tamano_mb | mensaje_error                                         |
      | Ropero 4 puertas | (ninguno)           | 0         | La imagen referencial es obligatoria según RN-01      |
      | Repisa flotante  | catalogo_mueble.pdf | 1.2       | Formato no permitido: adjunte archivo JPG, PNG o WEBP |
      | Centro de TV     | foto_sin_comprimir  | 8.5       | El archivo excede el límite máximo permitido de 2 MB  |
```

---

### FICHA HU-02 — Cotización Humana con Precio Sugerido y Nota Técnica
- **ID / Trazabilidad:** `HU-02` → `RF-02`, `RN-03`, `N-002`, `N-003`
- **Enunciado INVEST:** *Como **cotizador humano (dueña/diseñador)**, quiero **revisar la cola de solicitudes pendientes con su imagen, consultar el precio algorítmico sugerido y fijar el precio final con una nota técnica**, para **entregar presupuestos precisos, consistentes y auditables**.*
- **Estimación:** `3 Story Points` · **Métrica ISO 25010:** cálculo de sugerencia en cliente $\le 200\text{ ms}$; persistencia $\le 1.5\text{ s}$.

```gherkin
Feature: Fijación de Precio Final por Cotizador Humano (RF-02 / RN-03)
  Como cotizador humano
  Quiero evaluar solicitudes pendientes y registrar el precio final validado
  Para habilitar formalmente la propuesta comercial al cliente

  Scenario: Respuesta exitosa de cotización fijando precio final mayor a cero
    Given que existe la solicitud "SOL-2026-014" en estado "PENDIENTE" con precio sugerido de S/ 1,180.00
    When el cotizador fija el precio final en S/ 1,250.00 con la nota "Incluye correderas cierre suave"
    Then el sistema actualiza el estado de "SOL-2026-014" a "COTIZADA"
    And almacena el precio final como Decimal(10,2) igual a 1250.00 conservando el precio sugerido

  Scenario Outline: Rechazo de cotización por precio final inválido o nota vacía
    Given que existe la solicitud "SOL-2026-015" en estado "PENDIENTE"
    When el cotizador intenta guardar precio final "<precio>" con nota "<nota>"
    Then el sistema bloquea la operación
    And mantiene la solicitud en estado "PENDIENTE"
    And presenta el error "<error>"

    Examples:
      | precio | nota                   | error                                              |
      | 0      | Precio promocional     | El precio final debe ser estrictamente mayor a 0   |
      | -450   | Ajuste por descuento   | El precio final no puede ser negativo              |
      | 980.50 | (vacía)                | Debe incluir una nota técnica justificativa        |
```

---

### FICHA HU-03 — Conversión de Cotización a Pedido, Orden de Taller y Código UUID
- **ID / Trazabilidad:** `HU-03` → `RF-03`, `RN-02`, `RN-07`, `N-004`, `N-007`
- **Enunciado INVEST:** *Como **vendedor de tienda**, quiero **convertir una solicitud en estado `COTIZADA` en un pedido confirmado con orden de producción en taller y código único de seguimiento**, para **iniciar la fabricación sin ambigüedades y dar visibilidad inmediata al cliente**.*
- **Estimación:** `8 Story Points` · **Métrica ISO 25010:** transacción atómica (Pedido + Orden + actualización de solicitud) $\le 1.5\text{ s}$.

```gherkin
Feature: Conversión de Solicitud Cotizada a Pedido y Orden de Taller (RF-03 / RN-02)
  Como vendedor de tienda
  Quiero convertir solicitudes cotizadas en pedidos y órdenes de taller
  Para iniciar la fabricación y entregar el código de rastreo al cliente

  Scenario: Conversión exitosa de solicitud cotizada a pedido y orden EN_ESPERA
    Given que la solicitud "SOL-2026-014" se encuentra en estado "COTIZADA" por S/ 1,250.00
    When el vendedor confirma la conversión registrando un adelanto de S/ 625.00 vía "Yape"
    Then el sistema crea el Pedido en estado confirmado con saldo pendiente de S/ 625.00
    And genera un código único de seguimiento web (UUID)
    And crea automáticamente la Orden de Producción en estado inicial "EN_ESPERA"
    And actualiza la solicitud "SOL-2026-014" al estado "EN_CONTRATO"

  Scenario Outline: Bloqueo de conversión de solicitudes en estados no permitidos (RN-02)
    Given que la solicitud con código "<codigo>" se encuentra en estado "<estado_actual>"
    When el vendedor intenta convertir la solicitud en pedido y orden de taller
    Then el sistema bloquea la transacción
    And muestra el mensaje de error "<mensaje_error>"
    And no genera ninguna orden de producción en la base de datos

    Examples:
      | codigo       | estado_actual | mensaje_error                                        |
      | SOL-2026-001 | PENDIENTE     | La solicitud aún no ha sido cotizada por el cotizador |
      | SOL-2026-004 | RECHAZADA     | No se puede enviar a taller una solicitud rechazada  |
      | SOL-2026-009 | EN_CONTRATO   | La solicitud ya fue convertida previamente en pedido |
```

---

### FICHA HU-04 — Inventario CRUD con Semáforo Automático (Resumen BDD)
- **ID / Trazabilidad:** `HU-04` → `RF-04`, `RN-04`, `N-005` · **Estimación:** `5 SP`
- **Enunciado INVEST:** *Como **dueño de la mueblería**, quiero **administrar el catálogo de insumos (CRUD) y visualizar el semáforo automático de stock**, para **prevenir paradas de fabricación por desabastecimiento de melamina o herrajes**.*

```gherkin
Feature: Semáforo Dinámico de Inventario (RF-04 / RN-04)
  Scenario Outline: Cálculo automático del semáforo de stock según umbrales
    Given que el insumo "MEL-ROB-18" tiene un stock mínimo configurado de 10 unidades
    When se actualiza su stock actual a <stock_actual> unidades
    Then el semáforo de inventario muestra el estado "<color_semaforo>"

    Examples:
      | stock_actual | color_semaforo |
      | 10           | ROJO           |
      | 15           | AMARILLO       |
      | 16           | VERDE          |
```
