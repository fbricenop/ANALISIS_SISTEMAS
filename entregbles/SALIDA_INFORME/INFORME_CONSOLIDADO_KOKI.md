# INFORME FINAL CONSOLIDADO — KOKI-ERP/MES (MUEBLERÍA KOKI)
**Universidad Nacional Jorge Basadre Grohmann — ESIS · Análisis de Sistemas (2026-II)**

---

# PARTE I — ESPECIFICACIÓN Y MODELADO BASE

# ESQUEMA MAESTRO DE INGENIERÍA DE REQUISITOS Y MODELADO
## Sistema de Gestión Integral para la Empresa «KOKI MUEBLES»

**Estándares de Referencia:**  
* **ISO/IEC/IEEE 29148:2018:** *Requirements Engineering* (Sintaxis, verificación y criterios de calidad).  
* **ISO/IEC 25010:2023:** *Product Quality Model* (Cuantificación medible de atributos de calidad).  
* **BABOK v3:** *Elicitation, Traceability & Business Analysis*.  
* **OMG UML 2.5.1:** *Unified Modeling Language Specification*.  
* **RUP + Scrum:** Metodología híbrida (Fases RUP con entregas por Sprints).

---

## 1. ESTRATEGIA DE ARRANQUE: METODOLOGÍA DE INGENIERÍA

Para transformar las notas informales y entrevistas dispersas en un documento de especificación formal y trazable, el proceso sigue el siguiente flujo de cuatro capas:

```mermaid
flowchart LR
    A["Elicitación y Evidencias<br/>(E-01..E-04, O-01, C-01)"] --> B["Necesidades Crudas<br/>(N-001..N-008)"]
    B --> C["Reglas de Negocio<br/>(RN-KOK-XX)"]
    B --> D["Requisitos Funcionales<br/>(ISO 29148: RF-001..RF-008)"]
    B --> E["Requisitos No Funcionales<br/>(ISO 25010: RNF-001..RNF-007)"]
    D --> F["Modelado DFD & UML<br/>(Procesos, CU, Secuencia)"]
    E --> G["Modelado Físico & Notas<br/>(Despliegue, Componentes)"]
    F & G --> H["Matriz RTM<br/>(Trazabilidad 100%)"]
```

---

## 2. COMPLETADO Y CIERRE DE LA FICHA DEL SISTEMA (LÍMITES)

A partir del análisis del problema detectado en el taller y tienda, se formaliza la delimitación del proyecto:

| Campo Metodológico | Definición Formal para Koki Muebles |
| :--- | :--- |
| **Nombre del Sistema** | **KOKI-ERP/MES:** Sistema Web de Gestión de Ventas, Cotizaciones Técnicas, Inventario y Control de Producción de Muebles a Medida. |
| **Organización / Contexto** | Mueblería Koki (Tacna, Perú) — Venta presencial/WhatsApp, diseño a medida en melamina, corte externalizado y armado en taller propio. |
| **Proceso Principal (Core)** | **Gestión del Ciclo de Vida del Pedido a Medida:** Cotización paramétrica $\rightarrow$ Anticipo y Orden de Fabricación $\rightarrow$ Despiece y Envío a Corte $\rightarrow$ Armado $\rightarrow$ Despacho y Liquidación. |
| **Alcance Inicial (In Scope)** | • Módulo de cotizaciones paramétricas (dimensiones, planchas, herrajes, servicios, mallas y margen).<br>• Registro y validación de cobro de anticipos (50%) y emisión de comprobantes (Boleta/Factura SUNAT).<br>• Generación de Fichas Técnicas de Despiece y planos para carpinteros y empresa cortadora.<br>• Alertas de stock mínimo en insumos críticos (melamina, bisagras, correderas, luces LED).<br>• Panel de seguimiento de estados del pedido accesible por rol. |
| **Fuera de Alcance (Out of Scope)** | • Maquinado directo asistido por computadora (CNC/CAD automático).<br>• Geolocalización en tiempo real satelital de transportistas (se resolverá con registro de entregas móvil).<br>• Pasarela de pagos internacionales (se limitará a transferencias, Yape/Plin, POS y efectivo en PEN). |

---

## 3. FORMALIZACIÓN DE NECESIDADES CRUDAS Y EVIDENCIAS

Se unifican y cierran las 8 necesidades del negocio con su respectivo código de evidencia trazable:

| ID | Stakeholder | Expresión de Necesidad Cruda | Evidencia / Origen | Problema Mitigado |
| :---: | :--- | :--- | :---: | :--- |
| **N-001** | ST-001 (Dueño) | Centralizar el control de ingresos y egresos eliminando el cuaderno físico. | E-01 (Preg. 11, 12) | Cuadernos extraviados, desfase de caja y ventas informales no contabilizadas. |
| **N-002** | ST-002 (Caja/Contador) | Agilizar el cobro y comprobantes sin duplicar registros entre caja y SUNAT. | E-01 (Preg. 2, 11) | Sobrecarga de la cajera, doble registro manual y errores en montos de vuelto. |
| **N-003** | ST-003 (Vendedor) | Cotizar muebles en segundos con fórmulas exactas de planchas y accesorios. | E-01 (Preg. 2, 3) | Demora en cotizar, precios inconsistentes según el vendedor y pérdida de prospectos. |
| **N-004** | ST-004 (Carpintero) | Recibir fichas técnicas y despieces con cotas y medidas exactas sin borrones. | E-01 (Preg. 8, 9) | Fallas de ensamble, retrasos por bosquejos ambiguos y desperdicio de material. |
| **N-005** | ST-005 (Transportista) | Conocer la hoja de ruta con volumen de carga y dirección confirmada del cliente. | E-01 (Preg. 9) | Descoordinación en entregas y viajes no optimizados por volumen vehicular. |
| **N-006** | ST-006 (Cliente) | Consultar el estado de fabricación del pedido sin tener que llamar repetidamente. | E-01 (Preg. 10) | Saturación telefónica del vendedor con llamadas de *"¿cómo va mi pedido?"*. |
| **N-007** | ST-007 (Admin TI) | Acceder a un portal web responsive y ligero optimizado para conexiones móviles. | E-01 (Preg. 12, 13) | Conexión a internet inestable en taller; uso de planes de datos móviles de operadoras. |
| **N-008** | ST-001 (Dueño / Almacén)| Predecir el reabastecimiento antes de que se agoten las planchas o herrajes. | E-01 (Preg. 5, 6) | Paradas imprevistas de fabricación por quiebre de stock no avisado a tiempo. |

---

## 4. CATÁLOGO DE REGLAS DE NEGOCIO (RN-KOK)

> **Separación Metodológica:** Las reglas de negocio **no** son requisitos del sistema; son políticas y restricciones organizacionales que el software debe obligatoriamente hacer cumplir.

* **RN-KOK-01 (Cálculo de Cotización Paramétrica):**  
  $$PrecioVenta = \left( \sum (Planchas \times CostoPlancha \times (1 + \%Merma)) + CostoHerrajes + CostoAdicionales + ManoObra \right) \times (1 + \%MargenGanancia)$$
* **RN-KOK-02 (Anticipo Obligatorio de Inicio de Fabricación):**  
  Ningún pedido entra al estado `EN_COLA_PRODUCCION` sin haberse registrado un pago de anticipo no menor al **50%** del monto total cotizado.
* **RN-KOK-03 (Tolerancia de Retazos e Insumos):**  
  Toda plancha con corte útil remanente superior a $0.50 \times 0.50\text{ m}$ debe catalogarse como `RETAZO_REAPROVECHABLE` en almacén; remanentes menores son clasificados como `MERMA_DESECHO`.
* **RN-KOK-04 (Emisión Fiscal SUNAT):**  
  Todo comprobante emitido (Boleta o Factura) debe validarse electrónicamente con RUC/DNI válido y enviarse al OSE/SUNAT en un plazo máximo de 24 horas.
* **RN-KOK-05 (Liquidación Contra Entrega):**  
  El saldo restante del 50% debe cancelarse de forma previa o en el acto de entrega física del mueble antes de liberar la Guía de Despacho a estado `ENTREGADO`.

---

## 5. ESPECIFICACIÓN DE REQUISITOS FUNCIONALES (ISO/IEC/IEEE 29148)

> **Plantilla de Redacción ISO 29148:**  
> `[ID] El sistema deberá + [Verbo en Infinitivo] + [Objeto Directo] + [Condición / Regla de Negocio]`

| ID | Declaración del Requisito Funcional (ISO 29148) | Regla / Condición | Módulo |
| :---: | :--- | :---: | :---: |
| **RF-001** | **El sistema deberá calcular** el presupuesto total de un mueble personalizado en tiempo real a partir de las dimensiones ingresadas (alto, ancho, fondo), número de planchas de melamina, herrajes y acabados complementarios. | Cumpliendo la fórmula **RN-KOK-01**. | Cotizaciones |
| **RF-002** | **El sistema deberá registrar** el cobro de anticipos y pagos finales de pedidos emitiendo el comprobante de pago electrónico respectivo (Boleta o Factura). | Aplicando validación SUNAT (**RN-KOK-04**) y registrando el medio de pago (Efectivo, Yape, Tarjeta). | Ventas y Caja |
| **RF-003** | **El sistema deberá generar** la Ficha Técnica de Despiece estructurada y la Orden de Trabajo una vez verificado el anticipo. | Bloqueado hasta cumplir **RN-KOK-02**; detallando dimensiones para corte y lista de materiales. | Producción |
| **RF-004** | **El sistema deberá actualizar** y registrar los cambios de estado del ciclo de producción (`Cotizado` $\rightarrow$ `Anticipo Pagado` $\rightarrow$ `En Corte` $\rightarrow$ `En Armado` $\rightarrow$ `Listo para Despacho` $\rightarrow$ `Entregado`). | Restringido por perfil de usuario y con trazabilidad de fecha/hora y responsable. | Control Operativo |
| **RF-005** | **El sistema deberá emitir** la Hoja de Ruta y Guía de Despacho detallando dirección de entrega validada, contacto del cliente y volumen cúbico consolidado. | Sujeto a la condición de liquidación **RN-KOK-05**. | Logística y Despacho |
| **RF-006** | **El sistema deberá proveer** un canal de consulta pública de estado de pedido para el cliente mediante código único de seguimiento o DNI/RUC. | Mostrando barra de progreso y fecha estimada sin exponer datos financieros internos. | Portal Clientes |
| **RF-007** | **El sistema deberá descontar** automáticamente los insumos consumidos del stock y emitir alertas visuales y por correo al alcanzar el stock mínimo configurado. | Aplicando inventario perpetuo y clasificación de retazos según **RN-KOK-03**. | Almacén e Inventarios |
| **RF-008** | **El sistema deberá generar** reportes consolidados diarios y periódicos de ingresos brutos, cuentas por cobrar, margen por tipo de mueble y mermas registradas. | Filtrado por rango de fechas, vendedor y sucursal/taller. | Gestión Gerencial |

---

## 6. ESPECIFICACIÓN DE REQUISITOS NO FUNCIONALES (ISO/IEC 25010:2023)

| ID | Característica ISO 25010 | Subcaracterística | Métrica y Umbral Cuantificable | Mecanismo de Verificación |
| :---: | :--- | :--- | :--- | :--- |
| **RNF-001** | **Eficiencia de Desempeño** | Comportamiento Temporal | El tiempo de respuesta del servidor en consultas transaccionales debe ser **$\le 1.5$ segundos** bajo una carga concurrente de hasta 50 sesiones simultáneas. | Pruebas de carga con JMeter / k6 en percentil 95 ($P_{95}$). |
| **RNF-002** | **Eficiencia de Desempeño** | Consumo de Recursos | El consumo de ancho de banda no debe superar **$350\text{ KB}$** en la carga inicial de la página web en dispositivos móviles. | Auditoría Lighthouse / Chrome DevTools con throttling 3G/4G. |
| **RNF-003** | **Seguridad** | Confidencialidad e Integridad | El canal de comunicación debe implementar cifrado **TLS 1.3 con HTTPS estricto (HSTS)**; las contraseñas deben cifrarse con **Argon2id o bcrypt (cost factor $\ge 12$)**. | Análisis estático SAST y escaneo SSL Labs (calificación mínima A). |
| **RNF-004** | **Seguridad** | Control de Acceso | El sistema debe implementar control de acceso basado en roles (**RBAC**) con expiración de token JWT tras **30 minutos de inactividad**. | Pruebas de penetración y verificación de autorización en endpoints API. |
| **RNF-005** | **Usabilidad** | Accesibilidad y Adaptabilidad | La interfaz de usuario debe ser **100% responsive (Mobile First)**, operable en pantallas desde $360\text{px}$ de ancho cumpliendo WCAG 2.1 Nivel AA. | Pruebas de compatibilidad móvil en navegadores Chrome y Safari mobile. |
| **RNF-006** | **Fiabilidad** | Disponibilidad | La disponibilidad operativa del sistema debe ser igual o superior al **$99.5\%$ en horario comercial** (Lunes a Sábado, 08:00 a 20:00). | Monitoreo UptimeRobot / New Relic con tolerancia máxima de 4 horas/mes. |
| **RNF-007** | **Mantenibilidad** | Modularidad | La arquitectura debe estar desacoplada en capas (Clean Architecture / MVC API REST) con una cobertura mínima de pruebas unitarias del **$70\%$ en la capa de lógica de negocio**. | Reporte de cobertura Jest / PyTest integrado en CI/CD pipeline. |

---

## 7. MAPEO Y ASIGNACIÓN DE DIAGRAMAS (DFD & UML 2.5.1)

### 7.1. Regla Metodológica de Modelado
* **Los RF** se representan como **Procesos** en DFD, **Casos de Uso** (`CU-XXX`) en UML, y se expanden en diagramas de **Secuencia** y **Actividades**.
* **Los RNF NUNCA son óvalos de Casos de Uso.** Se representan como notas estereotipadas `<<constraint>>` en diagramas de clases/secuencia, y gobiernan la topología física en los diagramas de **Despliegue** y **Componentes**.

### 7.2. Matriz de Diagramas por Requisito

| ID Requisito | Tipo | Diagramas de Comportamiento Asignados | Diagramas Estructurales / Físicos Asignados |
| :---: | :---: | :--- | :--- |
| **RF-001** (Cotización) | RF | • DFD Nivel 1 (Subproceso 1.1)<br>• Caso de Uso: `CU-01 Cotizar Mueble`<br>• Diagrama de Secuencia: `DS-01 Cálculo de Cotización` | • Diagrama de Clases: `Cotizacion`, `DetalleCotizacion`, `ParametroMaterial` |
| **RF-002** (Ventas y SUNAT)| RF | • DFD Nivel 1 (Subproceso 1.2)<br>• Caso de Uso: `CU-02 Registrar Venta y Anticipo`<br>• Secuencia: `DS-02 Facturación y Emisión Electrónica` | • Clases: `ComprobantePago`, `Pago`, `Cliente`<br>• Componentes: Servicio OSE/SUNAT |
| **RF-003** (Despiece/OT) | RF | • DFD Nivel 1 (Subproceso 2.1)<br>• Caso de Uso: `CU-03 Generar Ficha de Despiece`<br>• Actividades: `DA-03 Flujo de Despiece y Envío a Taller` | • Clases: `OrdenTrabajo`, `PiezaDespiece`, `HojaCorte` |
| **RF-004** (Estados Pedido) | RF | • DFD Nivel 0 (Proceso 2.0 Producción)<br>• Diagrama de Máquina de Estados: `ME-01 Ciclo de Vida del Pedido` | • Clases: `Pedido`, `EstadoPedido`, `HistorialEstado` |
| **RF-005** (Despacho) | RF | • DFD Nivel 1 (Subproceso 3.1)<br>• Caso de Uso: `CU-05 Emitir Guía de Despacho` | • Clases: `GuiaDespacho`, `Transportista`, `RutaEntrega` |
| **RF-006** (Consulta Cliente)| RF | • DFD Nivel 0 (Flujo de Consulta Cliente)<br>• Caso de Uso: `CU-06 Rastrear Estado de Pedido` | • Despliegue: Acceso público HTTPS Web Portal |
| **RF-007** (Alertas Stock) | RF | • DFD Nivel 1 (Subproceso 4.1 Descontar Stock)<br>• Actividades: `DA-07 Evaluación de Umbral de Almacén` | • Clases: `Material`, `Retazo`, `Kardex`, `AlertaStock` |
| **RNF-001 / 002** (Rendimiento)| RNF| — | • Diagrama de Despliegue: Nginx Cache, compresión Gzip |
| **RNF-003 / 004** (Seguridad)| RNF | • Notas en CU: `{Autenticación JWT, Rol=Cajero}` | • Despliegue: Gateway TLS 1.3, Firewall, DB cifrada |
| **RNF-005** (Responsive) | RNF | — | • Componentes: Interfaz Frontend SPA / PWA Mobile |
| **RNF-007** (Clean Arch) | RNF | — | • Diagrama de Paquetes y Diagrama de Componentes |

---

## 8. ESPECIFICACIÓN VISUAL DE DIAGRAMAS (MERMAID)

### 8.1. DFD Contexto (Nivel 0.0) — Sistema Koki Muebles

```mermaid
flowchart TD
    subgraph Koki_Muebles_Contexto["DFD NIVEL 0.0: CONTEXTO GLOBAL"]
        P0(("0.0<br/>SISTEMA DE GESTIÓN Y<br/>CONTROL DE PRODUCCIÓN<br/>KOKI MUEBLES"))
    end

    E1["Cliente"]
    E2["Vendedor / Cajera"]
    E3["Maestro Carpintero"]
    E4["Empresa de Corte Externa"]
    E5["Transportista"]
    E6["SUNAT / OSE"]
    E7["Dueño / Administrador"]

    %% Flujos de Entrada y Salida
    E1 -->|"Solicitud cotización, Datos de contacto"| P0
    P0 -->|"Cotización estimada, Estado de pedido"| P0
    P0 -->|"Comprobante de pago"| E1

    E2 -->|"Medidas del mueble, Registro de anticipo"| P0
    P0 -->|"Monto total calculado, Confirmación de caja"| E2

    P0 -->|"Ficha técnica de armado, Lista de materiales"| E3
    E3 -->|"Actualización de avance de ensamble"| P0

    P0 -->|"Plano de optimización y medidas de corte"| E4
    E4 -->|"Notificación de corte completado"| P0

    P0 -->|"Hoja de ruta, Guía de despacho"| E5
    E5 -->|"Constancia de entrega al cliente"| P0

    P0 -->|"Trama de comprobante electrónico (XML)"| E6
    E6 -->|"Constancia de recepción CDR validada"| P0

    P0 -->|"Reportes financieros, Alertas de stock crítico"| E7
```

---

### 8.2. Diagrama de Casos de Uso General (UML 2.5.1)

```mermaid
flowchart LR
    subgraph Actors["Actores del Negocio"]
        V[("Vendedor")]
        C[("Cajera")]
        K[("Carpintero")]
        T[("Transportista")]
        A[("Dueño / Admin")]
        CL[("Cliente")]
    end

    subgraph Boundary["Límite del Sistema: KOKI-ERP"]
        CU01(["CU-01: Cotizar Mueble a Medida"])
        CU02(["CU-02: Registrar Venta y Anticipo"])
        CU03(["CU-03: Generar Comprobante Electrónico"])
        CU04(["CU-04: Generar Orden de Trabajo y Despiece"])
        CU05(["CU-05: Actualizar Estado de Fabricación"])
        CU06(["CU-06: Emitir Guía de Despacho"])
        CU07(["CU-07: Monitorear Stock y Retazos"])
        CU08(["CU-08: Consultar Estado de Pedido"])
        CU09(["CU-09: Generar Reportes Gerenciales"])
    end

    V --> CU01
    C --> CU02
    CU02 -.->|"<<include>>"| CU03
    CU02 -.->|"<<include>>"| CU04
    K --> CU05
    T --> CU06
    A --> CU07
    A --> CU09
    CL --> CU08

    note1["{RN-KOK-02: Requiere 50% anticipo}"] -.- CU04
    note2["{RN-KOK-04: Integración SUNAT}"] -.- CU03
```

---

### 8.3. Diagrama de Máquina de Estados: Ciclo de Vida del Pedido

```mermaid
stateDiagram-v2
    [*] --> COTIZADO: Cliente solicita mueble
    COTIZADO --> CANCELADO: Expira validez (15 días)
    
    COTIZADO --> ANTICIPO_PAGADO: Registro de cobro [Monto >= 50% según RN-KOK-02]
    
    ANTICIPO_PAGADO --> EN_DISENO_DESPIECE: Vendedor emite Orden de Trabajo
    
    EN_DISENO_DESPIECE --> EN_CORTE: Plano enviado a empresa cortadora
    
    EN_CORTE --> EN_TALLER_ARMADO: Retorno de planchas cortadas
    
    EN_TALLER_ARMADO --> LISTO_DESPACHO: Carpintero finaliza ensamble
    
    LISTO_DESPACHO --> EN_RUTA_ENTREGA: Chofer recibe Hoja de Ruta
    
    EN_RUTA_ENTREGA --> ENTREGADO_LIQUIDADO: Pago saldo 50% verificado [RN-KOK-05]
    
    ENTREGADO_LIQUIDADO --> [*]
```

---

### 8.4. Diagrama de Secuencia: Cotización y Registro de Anticipo (RF-001, RF-002)

```mermaid
sequenceDiagram
    autonumber
    actor V as Vendedor
    actor C as Cajera
    participant UI as :CotizadorView (Boundary)
    participant Ctrl as :VentaController (Control)
    participant Serv as :CalculoCotizacionService
    participant Ped as :Pedido (Entity)
    participant Comp as :FacturacionService
    participant DB as :BaseDeDatos

    V->>UI: Ingresar medidas (alto, ancho, fondo) y materiales
    UI->>Ctrl: solicitarCotizacion(medidas, materiales)
    Ctrl->>Serv: calcularPresupuesto(medidas, materiales)
    Note over Serv: Aplica RN-KOK-01<br/>(Planchas + Herrajes + %Merma + Margen)
    Serv-->>Ctrl: presupuestoCalculado
    Ctrl-->>UI: mostrarResumenCotizacion()
    
    V->>C: Derivar cliente para pago de anticipo (50%)
    C->>UI: registrarPagoAnticipo(idCotizacion, monto, medioPago)
    UI->>Ctrl: procesarAnticipo(idCotizacion, monto)
    
    alt Monto < 50% del Total
        Ctrl-->>UI: Error: Anticipo no cumple RN-KOK-02
    else Monto >= 50% del Total
        Ctrl->>Ped: crearPedidoConfirmado(datos, anticipo)
        Ctrl->>DB: guardarPedido(id, "ANTICIPO_PAGADO")
        Ctrl->>Comp: emitirBoletaAnticipo(datosFiscales)
        Comp-->>Ctrl: CDR_Aprobado_SUNAT
        Ctrl-->>UI: Confirmación exitosa + PDF Boleta + Orden Trabajo
    end
```

---

### 8.5. Diagrama de Arquitectura y Despliegue Físico (Reflejo de RNF)

```mermaid
flowchart TD
    subgraph Clientes["Entorno Cliente (Dispositivos Móviles / Tienda)"]
        NavegadorTaller["Navegador Móvil Taller / Chofer<br/>(Pantalla >= 360px - RNF-005)"]
        PCCaja["PC Escritorio Tienda / Caja<br/>(Chrome Navegador Web)"]
    end

    subgraph ServidorNginx["Servidor Web & Proxy Inverso"]
        Nginx["Nginx Gateway<br/>• Terminación TLS 1.3 (RNF-003)<br/>• Compresión Gzip (RNF-002)<br/>• Rate Limiting"]
    end

    subgraph ServidorApp["Servidor de Aplicaciones (Node.js / Python FastApi)"]
        API["Backend API REST<br/>• Autenticación JWT (RNF-004)<br/>• Arquitectura en Capas (RNF-007)<br/>• Pool de Conexiones DB"]
    end

    subgraph ServidorDatos["Servidor de Persistencia"]
        PostgreSQL[("Base de Datos Relacional<br/>PostgreSQL 16<br/>• Cifrado en reposo AES-256<br/>• Índices para T < 1.5s (RNF-001)")]
    end

    subgraph Externos["Servicios Externos"]
        SUNAT["Servidor SUNAT / OSE<br/>(Webservice SOAP/REST)"]
    end

    NavegadorTaller -->|"HTTPS :443 (TLS 1.3)"| Nginx
    PCCaja -->|"HTTPS :443 (TLS 1.3)"| Nginx
    Nginx -->|"Proxy Reverso HTTP Interno"| API
    API -->|"TCP / Cifrado Local"| PostgreSQL
    API -.->|"Envío de Comprobantes XML"| SUNAT
```

---

## 9. MATRIZ DE TRAZABILIDAD DE REQUISITOS (RTM - ESTRUCTURA FORMAL)

| Módulo | Necesidad Cruda | Regla de Negocio (RN) | Requisito Funcional (ISO 29148) | Requisito No Funcional (ISO 25010) | Diagrama DFD | Diagrama UML | Caso de Prueba / Verificación |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Cotización** | N-003 | RN-KOK-01 | **RF-001** | RNF-001 ($\le 1.5\text{s}$) | DFD 1.1 | CU-01, DS-01, Clases | CP-COT-01 (Cálculo exacto con mermas) |
| **Ventas / Caja** | N-001, N-002 | RN-KOK-02, RN-KOK-04 | **RF-002** | RNF-003 (TLS 1.3), RNF-004 | DFD 1.2 | CU-02, CU-03, DS-02 | CP-VTA-02 (Rechazo de anticipo < 50%) |
| **Producción** | N-004 | RN-KOK-02 | **RF-003** | RNF-005 (Móvil) | DFD 2.1 | CU-04, DA-03 | CP-PRD-01 (Generación de medidas de corte) |
| **Seguimiento** | N-006 | RN-KOK-02 | **RF-004**, **RF-006**| RNF-002 (Carga liviana) | DFD 2.0 | ME-01 (Estados), CU-08 | CP-TRK-01 (Transición correcta de estados) |
| **Almacén** | N-008 | RN-KOK-03 | **RF-007** | RNF-006 (Alta Disponibilidad)| DFD 4.1 | CU-07, DA-07 | CP-ALM-01 (Disparo de alerta stock < mínimo)|
| **Despacho** | N-005 | RN-KOK-05 | **RF-005** | RNF-005 (Responsive) | DFD 3.1 | CU-06, Despliegue | CP-DSP-01 (Validación de saldo antes de entrega)|

---

## 10. HOJA DE RUTA DE REDACCIÓN RECOMENDADA

1. **Fase Incepción (Completar Documentación Base):**  
   Incorporar la ficha de caso cerrada (Sección 2), la tabla de 8 necesidades (Sección 3) y el catálogo de Reglas de Negocio (Sección 4).
2. **Fase Elaboración 1 (Especificación ISO):**  
   Redactar las fichas detalladas de **RF-001 a RF-008** con la sintaxis obligatoria y la tabla de **RNF cuantificados**.
3. **Fase Elaboración 2 (Modelado de Procesos y Software):**  
   Insertar el DFD de Contexto (0.0), el DFD Nivel 0 (arquitectura core), y los diagramas UML (Casos de Uso, Secuencia, Estados y Despliegue).
4. **Fase Cierre (Trazabilidad RTM):**  
   Llenar la tabla RTM asegurando que ningún requisito funcional quede sin diagrama ni caso de prueba asociado.


---

# PARTE II — ANEXOS DEL EXPEDIENTE FINAL (RÚBRICA C5–C13)


<!-- ANEXO 0 — ESQUEMA MAESTRO SRS & RTM: ESQUEMA_MAESTRO_KOKI.md -->

# ESQUEMA MAESTRO DE INGENIERÍA DE REQUISITOS Y MODELADO
## Sistema de Gestión Integral para la Empresa «KOKI MUEBLES»

**Estándares de Referencia:**  
* **ISO/IEC/IEEE 29148:2018:** *Requirements Engineering* (Sintaxis, verificación y criterios de calidad).  
* **ISO/IEC 25010:2023:** *Product Quality Model* (Cuantificación medible de atributos de calidad).  
* **BABOK v3:** *Elicitation, Traceability & Business Analysis*.  
* **OMG UML 2.5.1:** *Unified Modeling Language Specification*.  
* **RUP + Scrum:** Metodología híbrida (Fases RUP con entregas por Sprints).

---

## 1. ESTRATEGIA DE ARRANQUE: METODOLOGÍA DE INGENIERÍA

Para transformar las notas informales y entrevistas dispersas en un documento de especificación formal y trazable, el proceso sigue el siguiente flujo de cuatro capas:

```mermaid
flowchart LR
    A["Elicitación y Evidencias<br/>(E-01..E-04, O-01, C-01)"] --> B["Necesidades Crudas<br/>(N-001..N-008)"]
    B --> C["Reglas de Negocio<br/>(RN-KOK-XX)"]
    B --> D["Requisitos Funcionales<br/>(ISO 29148: RF-001..RF-008)"]
    B --> E["Requisitos No Funcionales<br/>(ISO 25010: RNF-001..RNF-007)"]
    D --> F["Modelado DFD & UML<br/>(Procesos, CU, Secuencia)"]
    E --> G["Modelado Físico & Notas<br/>(Despliegue, Componentes)"]
    F & G --> H["Matriz RTM<br/>(Trazabilidad 100%)"]
```

---

## 2. COMPLETADO Y CIERRE DE LA FICHA DEL SISTEMA (LÍMITES)

A partir del análisis del problema detectado en el taller y tienda, se formaliza la delimitación del proyecto:

| Campo Metodológico | Definición Formal para Koki Muebles |
| :--- | :--- |
| **Nombre del Sistema** | **KOKI-ERP/MES:** Sistema Web de Gestión de Ventas, Cotizaciones Técnicas, Inventario y Control de Producción de Muebles a Medida. |
| **Organización / Contexto** | Mueblería Koki (Tacna, Perú) — Venta presencial/WhatsApp, diseño a medida en melamina, corte externalizado y armado en taller propio. |
| **Proceso Principal (Core)** | **Gestión del Ciclo de Vida del Pedido a Medida:** Cotización paramétrica $\rightarrow$ Anticipo y Orden de Fabricación $\rightarrow$ Despiece y Envío a Corte $\rightarrow$ Armado $\rightarrow$ Despacho y Liquidación. |
| **Alcance Inicial (In Scope)** | • Módulo de cotizaciones paramétricas (dimensiones, planchas, herrajes, servicios, mallas y margen).<br>• Registro y validación de cobro de anticipos (50%) y emisión de comprobantes (Boleta/Factura SUNAT).<br>• Generación de Fichas Técnicas de Despiece y planos para carpinteros y empresa cortadora.<br>• Alertas de stock mínimo en insumos críticos (melamina, bisagras, correderas, luces LED).<br>• Panel de seguimiento de estados del pedido accesible por rol. |
| **Fuera de Alcance (Out of Scope)** | • Maquinado directo asistido por computadora (CNC/CAD automático).<br>• Geolocalización en tiempo real satelital de transportistas (se resolverá con registro de entregas móvil).<br>• Pasarela de pagos internacionales (se limitará a transferencias, Yape/Plin, POS y efectivo en PEN). |

---

## 3. FORMALIZACIÓN DE NECESIDADES CRUDAS Y EVIDENCIAS

Se unifican y cierran las 8 necesidades del negocio con su respectivo código de evidencia trazable:

| ID | Stakeholder | Expresión de Necesidad Cruda | Evidencia / Origen | Problema Mitigado |
| :---: | :--- | :--- | :---: | :--- |
| **N-001** | ST-001 (Dueño) | Centralizar el control de ingresos y egresos eliminando el cuaderno físico. | E-01 (Preg. 11, 12) | Cuadernos extraviados, desfase de caja y ventas informales no contabilizadas. |
| **N-002** | ST-002 (Caja/Contador) | Agilizar el cobro y comprobantes sin duplicar registros entre caja y SUNAT. | E-01 (Preg. 2, 11) | Sobrecarga de la cajera, doble registro manual y errores en montos de vuelto. |
| **N-003** | ST-003 (Vendedor) | Cotizar muebles en segundos con fórmulas exactas de planchas y accesorios. | E-01 (Preg. 2, 3) | Demora en cotizar, precios inconsistentes según el vendedor y pérdida de prospectos. |
| **N-004** | ST-004 (Carpintero) | Recibir fichas técnicas y despieces con cotas y medidas exactas sin borrones. | E-01 (Preg. 8, 9) | Fallas de ensamble, retrasos por bosquejos ambiguos y desperdicio de material. |
| **N-005** | ST-005 (Transportista) | Conocer la hoja de ruta con volumen de carga y dirección confirmada del cliente. | E-01 (Preg. 9) | Descoordinación en entregas y viajes no optimizados por volumen vehicular. |
| **N-006** | ST-006 (Cliente) | Consultar el estado de fabricación del pedido sin tener que llamar repetidamente. | E-01 (Preg. 10) | Saturación telefónica del vendedor con llamadas de *"¿cómo va mi pedido?"*. |
| **N-007** | ST-007 (Admin TI) | Acceder a un portal web responsive y ligero optimizado para conexiones móviles. | E-01 (Preg. 12, 13) | Conexión a internet inestable en taller; uso de planes de datos móviles de operadoras. |
| **N-008** | ST-001 (Dueño / Almacén)| Predecir el reabastecimiento antes de que se agoten las planchas o herrajes. | E-01 (Preg. 5, 6) | Paradas imprevistas de fabricación por quiebre de stock no avisado a tiempo. |

---

## 4. CATÁLOGO DE REGLAS DE NEGOCIO (RN-KOK)

> **Separación Metodológica:** Las reglas de negocio **no** son requisitos del sistema; son políticas y restricciones organizacionales que el software debe obligatoriamente hacer cumplir.

* **RN-KOK-01 (Cálculo de Cotización Paramétrica):**  
  $$PrecioVenta = \left( \sum (Planchas \times CostoPlancha \times (1 + \%Merma)) + CostoHerrajes + CostoAdicionales + ManoObra \right) \times (1 + \%MargenGanancia)$$
* **RN-KOK-02 (Anticipo Obligatorio de Inicio de Fabricación):**  
  Ningún pedido entra al estado `EN_COLA_PRODUCCION` sin haberse registrado un pago de anticipo no menor al **50%** del monto total cotizado.
* **RN-KOK-03 (Tolerancia de Retazos e Insumos):**  
  Toda plancha con corte útil remanente superior a $0.50 \times 0.50\text{ m}$ debe catalogarse como `RETAZO_REAPROVECHABLE` en almacén; remanentes menores son clasificados como `MERMA_DESECHO`.
* **RN-KOK-04 (Emisión Fiscal SUNAT):**  
  Todo comprobante emitido (Boleta o Factura) debe validarse electrónicamente con RUC/DNI válido y enviarse al OSE/SUNAT en un plazo máximo de 24 horas.
* **RN-KOK-05 (Liquidación Contra Entrega):**  
  El saldo restante del 50% debe cancelarse de forma previa o en el acto de entrega física del mueble antes de liberar la Guía de Despacho a estado `ENTREGADO`.

---

## 5. ESPECIFICACIÓN DE REQUISITOS FUNCIONALES (ISO/IEC/IEEE 29148)

> **Plantilla de Redacción ISO 29148:**  
> `[ID] El sistema deberá + [Verbo en Infinitivo] + [Objeto Directo] + [Condición / Regla de Negocio]`

| ID | Declaración del Requisito Funcional (ISO 29148) | Regla / Condición | Módulo |
| :---: | :--- | :---: | :---: |
| **RF-001** | **El sistema deberá calcular** el presupuesto total de un mueble personalizado en tiempo real a partir de las dimensiones ingresadas (alto, ancho, fondo), número de planchas de melamina, herrajes y acabados complementarios. | Cumpliendo la fórmula **RN-KOK-01**. | Cotizaciones |
| **RF-002** | **El sistema deberá registrar** el cobro de anticipos y pagos finales de pedidos emitiendo el comprobante de pago electrónico respectivo (Boleta o Factura). | Aplicando validación SUNAT (**RN-KOK-04**) y registrando el medio de pago (Efectivo, Yape, Tarjeta). | Ventas y Caja |
| **RF-003** | **El sistema deberá generar** la Ficha Técnica de Despiece estructurada y la Orden de Trabajo una vez verificado el anticipo. | Bloqueado hasta cumplir **RN-KOK-02**; detallando dimensiones para corte y lista de materiales. | Producción |
| **RF-004** | **El sistema deberá actualizar** y registrar los cambios de estado del ciclo de producción (`Cotizado` $\rightarrow$ `Anticipo Pagado` $\rightarrow$ `En Corte` $\rightarrow$ `En Armado` $\rightarrow$ `Listo para Despacho` $\rightarrow$ `Entregado`). | Restringido por perfil de usuario y con trazabilidad de fecha/hora y responsable. | Control Operativo |
| **RF-005** | **El sistema deberá emitir** la Hoja de Ruta y Guía de Despacho detallando dirección de entrega validada, contacto del cliente y volumen cúbico consolidado. | Sujeto a la condición de liquidación **RN-KOK-05**. | Logística y Despacho |
| **RF-006** | **El sistema deberá proveer** un canal de consulta pública de estado de pedido para el cliente mediante código único de seguimiento o DNI/RUC. | Mostrando barra de progreso y fecha estimada sin exponer datos financieros internos. | Portal Clientes |
| **RF-007** | **El sistema deberá descontar** automáticamente los insumos consumidos del stock y emitir alertas visuales y por correo al alcanzar el stock mínimo configurado. | Aplicando inventario perpetuo y clasificación de retazos según **RN-KOK-03**. | Almacén e Inventarios |
| **RF-008** | **El sistema deberá generar** reportes consolidados diarios y periódicos de ingresos brutos, cuentas por cobrar, margen por tipo de mueble y mermas registradas. | Filtrado por rango de fechas, vendedor y sucursal/taller. | Gestión Gerencial |

---

## 6. ESPECIFICACIÓN DE REQUISITOS NO FUNCIONALES (ISO/IEC 25010:2023)

| ID | Característica ISO 25010 | Subcaracterística | Métrica y Umbral Cuantificable | Mecanismo de Verificación |
| :---: | :--- | :--- | :--- | :--- |
| **RNF-001** | **Eficiencia de Desempeño** | Comportamiento Temporal | El tiempo de respuesta del servidor en consultas transaccionales debe ser **$\le 1.5$ segundos** bajo una carga concurrente de hasta 50 sesiones simultáneas. | Pruebas de carga con JMeter / k6 en percentil 95 ($P_{95}$). |
| **RNF-002** | **Eficiencia de Desempeño** | Consumo de Recursos | El consumo de ancho de banda no debe superar **$350\text{ KB}$** en la carga inicial de la página web en dispositivos móviles. | Auditoría Lighthouse / Chrome DevTools con throttling 3G/4G. |
| **RNF-003** | **Seguridad** | Confidencialidad e Integridad | El canal de comunicación debe implementar cifrado **TLS 1.3 con HTTPS estricto (HSTS)**; las contraseñas deben cifrarse con **Argon2id o bcrypt (cost factor $\ge 12$)**. | Análisis estático SAST y escaneo SSL Labs (calificación mínima A). |
| **RNF-004** | **Seguridad** | Control de Acceso | El sistema debe implementar control de acceso basado en roles (**RBAC**) con expiración de token JWT tras **30 minutos de inactividad**. | Pruebas de penetración y verificación de autorización en endpoints API. |
| **RNF-005** | **Usabilidad** | Accesibilidad y Adaptabilidad | La interfaz de usuario debe ser **100% responsive (Mobile First)**, operable en pantallas desde $360\text{px}$ de ancho cumpliendo WCAG 2.1 Nivel AA. | Pruebas de compatibilidad móvil en navegadores Chrome y Safari mobile. |
| **RNF-006** | **Fiabilidad** | Disponibilidad | La disponibilidad operativa del sistema debe ser igual o superior al **$99.5\%$ en horario comercial** (Lunes a Sábado, 08:00 a 20:00). | Monitoreo UptimeRobot / New Relic con tolerancia máxima de 4 horas/mes. |
| **RNF-007** | **Mantenibilidad** | Modularidad | La arquitectura debe estar desacoplada en capas (Clean Architecture / MVC API REST) con una cobertura mínima de pruebas unitarias del **$70\%$ en la capa de lógica de negocio**. | Reporte de cobertura Jest / PyTest integrado en CI/CD pipeline. |

---

## 7. MAPEO Y ASIGNACIÓN DE DIAGRAMAS (DFD & UML 2.5.1)

### 7.1. Regla Metodológica de Modelado
* **Los RF** se representan como **Procesos** en DFD, **Casos de Uso** (`CU-XXX`) en UML, y se expanden en diagramas de **Secuencia** y **Actividades**.
* **Los RNF NUNCA son óvalos de Casos de Uso.** Se representan como notas estereotipadas `<<constraint>>` en diagramas de clases/secuencia, y gobiernan la topología física en los diagramas de **Despliegue** y **Componentes**.

### 7.2. Matriz de Diagramas por Requisito

| ID Requisito | Tipo | Diagramas de Comportamiento Asignados | Diagramas Estructurales / Físicos Asignados |
| :---: | :---: | :--- | :--- |
| **RF-001** (Cotización) | RF | • DFD Nivel 1 (Subproceso 1.1)<br>• Caso de Uso: `CU-01 Cotizar Mueble`<br>• Diagrama de Secuencia: `DS-01 Cálculo de Cotización` | • Diagrama de Clases: `Cotizacion`, `DetalleCotizacion`, `ParametroMaterial` |
| **RF-002** (Ventas y SUNAT)| RF | • DFD Nivel 1 (Subproceso 1.2)<br>• Caso de Uso: `CU-02 Registrar Venta y Anticipo`<br>• Secuencia: `DS-02 Facturación y Emisión Electrónica` | • Clases: `ComprobantePago`, `Pago`, `Cliente`<br>• Componentes: Servicio OSE/SUNAT |
| **RF-003** (Despiece/OT) | RF | • DFD Nivel 1 (Subproceso 2.1)<br>• Caso de Uso: `CU-03 Generar Ficha de Despiece`<br>• Actividades: `DA-03 Flujo de Despiece y Envío a Taller` | • Clases: `OrdenTrabajo`, `PiezaDespiece`, `HojaCorte` |
| **RF-004** (Estados Pedido) | RF | • DFD Nivel 0 (Proceso 2.0 Producción)<br>• Diagrama de Máquina de Estados: `ME-01 Ciclo de Vida del Pedido` | • Clases: `Pedido`, `EstadoPedido`, `HistorialEstado` |
| **RF-005** (Despacho) | RF | • DFD Nivel 1 (Subproceso 3.1)<br>• Caso de Uso: `CU-05 Emitir Guía de Despacho` | • Clases: `GuiaDespacho`, `Transportista`, `RutaEntrega` |
| **RF-006** (Consulta Cliente)| RF | • DFD Nivel 0 (Flujo de Consulta Cliente)<br>• Caso de Uso: `CU-06 Rastrear Estado de Pedido` | • Despliegue: Acceso público HTTPS Web Portal |
| **RF-007** (Alertas Stock) | RF | • DFD Nivel 1 (Subproceso 4.1 Descontar Stock)<br>• Actividades: `DA-07 Evaluación de Umbral de Almacén` | • Clases: `Material`, `Retazo`, `Kardex`, `AlertaStock` |
| **RNF-001 / 002** (Rendimiento)| RNF| — | • Diagrama de Despliegue: Nginx Cache, compresión Gzip |
| **RNF-003 / 004** (Seguridad)| RNF | • Notas en CU: `{Autenticación JWT, Rol=Cajero}` | • Despliegue: Gateway TLS 1.3, Firewall, DB cifrada |
| **RNF-005** (Responsive) | RNF | — | • Componentes: Interfaz Frontend SPA / PWA Mobile |
| **RNF-007** (Clean Arch) | RNF | — | • Diagrama de Paquetes y Diagrama de Componentes |

---

## 8. ESPECIFICACIÓN VISUAL DE DIAGRAMAS (MERMAID)

### 8.1. DFD Contexto (Nivel 0.0) — Sistema Koki Muebles

```mermaid
flowchart TD
    subgraph Koki_Muebles_Contexto["DFD NIVEL 0.0: CONTEXTO GLOBAL"]
        P0(("0.0<br/>SISTEMA DE GESTIÓN Y<br/>CONTROL DE PRODUCCIÓN<br/>KOKI MUEBLES"))
    end

    E1["Cliente"]
    E2["Vendedor / Cajera"]
    E3["Maestro Carpintero"]
    E4["Empresa de Corte Externa"]
    E5["Transportista"]
    E6["SUNAT / OSE"]
    E7["Dueño / Administrador"]

    %% Flujos de Entrada y Salida
    E1 -->|"Solicitud cotización, Datos de contacto"| P0
    P0 -->|"Cotización estimada, Estado de pedido"| P0
    P0 -->|"Comprobante de pago"| E1

    E2 -->|"Medidas del mueble, Registro de anticipo"| P0
    P0 -->|"Monto total calculado, Confirmación de caja"| E2

    P0 -->|"Ficha técnica de armado, Lista de materiales"| E3
    E3 -->|"Actualización de avance de ensamble"| P0

    P0 -->|"Plano de optimización y medidas de corte"| E4
    E4 -->|"Notificación de corte completado"| P0

    P0 -->|"Hoja de ruta, Guía de despacho"| E5
    E5 -->|"Constancia de entrega al cliente"| P0

    P0 -->|"Trama de comprobante electrónico (XML)"| E6
    E6 -->|"Constancia de recepción CDR validada"| P0

    P0 -->|"Reportes financieros, Alertas de stock crítico"| E7
```

---

### 8.2. Diagrama de Casos de Uso General (UML 2.5.1)

```mermaid
flowchart LR
    subgraph Actors["Actores del Negocio"]
        V[("Vendedor")]
        C[("Cajera")]
        K[("Carpintero")]
        T[("Transportista")]
        A[("Dueño / Admin")]
        CL[("Cliente")]
    end

    subgraph Boundary["Límite del Sistema: KOKI-ERP"]
        CU01(["CU-01: Cotizar Mueble a Medida"])
        CU02(["CU-02: Registrar Venta y Anticipo"])
        CU03(["CU-03: Generar Comprobante Electrónico"])
        CU04(["CU-04: Generar Orden de Trabajo y Despiece"])
        CU05(["CU-05: Actualizar Estado de Fabricación"])
        CU06(["CU-06: Emitir Guía de Despacho"])
        CU07(["CU-07: Monitorear Stock y Retazos"])
        CU08(["CU-08: Consultar Estado de Pedido"])
        CU09(["CU-09: Generar Reportes Gerenciales"])
    end

    V --> CU01
    C --> CU02
    CU02 -.->|"<<include>>"| CU03
    CU02 -.->|"<<include>>"| CU04
    K --> CU05
    T --> CU06
    A --> CU07
    A --> CU09
    CL --> CU08

    note1["{RN-KOK-02: Requiere 50% anticipo}"] -.- CU04
    note2["{RN-KOK-04: Integración SUNAT}"] -.- CU03
```

---

### 8.3. Diagrama de Máquina de Estados: Ciclo de Vida del Pedido

```mermaid
stateDiagram-v2
    [*] --> COTIZADO: Cliente solicita mueble
    COTIZADO --> CANCELADO: Expira validez (15 días)
    
    COTIZADO --> ANTICIPO_PAGADO: Registro de cobro [Monto >= 50% según RN-KOK-02]
    
    ANTICIPO_PAGADO --> EN_DISENO_DESPIECE: Vendedor emite Orden de Trabajo
    
    EN_DISENO_DESPIECE --> EN_CORTE: Plano enviado a empresa cortadora
    
    EN_CORTE --> EN_TALLER_ARMADO: Retorno de planchas cortadas
    
    EN_TALLER_ARMADO --> LISTO_DESPACHO: Carpintero finaliza ensamble
    
    LISTO_DESPACHO --> EN_RUTA_ENTREGA: Chofer recibe Hoja de Ruta
    
    EN_RUTA_ENTREGA --> ENTREGADO_LIQUIDADO: Pago saldo 50% verificado [RN-KOK-05]
    
    ENTREGADO_LIQUIDADO --> [*]
```

---

### 8.4. Diagrama de Secuencia: Cotización y Registro de Anticipo (RF-001, RF-002)

```mermaid
sequenceDiagram
    autonumber
    actor V as Vendedor
    actor C as Cajera
    participant UI as :CotizadorView (Boundary)
    participant Ctrl as :VentaController (Control)
    participant Serv as :CalculoCotizacionService
    participant Ped as :Pedido (Entity)
    participant Comp as :FacturacionService
    participant DB as :BaseDeDatos

    V->>UI: Ingresar medidas (alto, ancho, fondo) y materiales
    UI->>Ctrl: solicitarCotizacion(medidas, materiales)
    Ctrl->>Serv: calcularPresupuesto(medidas, materiales)
    Note over Serv: Aplica RN-KOK-01<br/>(Planchas + Herrajes + %Merma + Margen)
    Serv-->>Ctrl: presupuestoCalculado
    Ctrl-->>UI: mostrarResumenCotizacion()
    
    V->>C: Derivar cliente para pago de anticipo (50%)
    C->>UI: registrarPagoAnticipo(idCotizacion, monto, medioPago)
    UI->>Ctrl: procesarAnticipo(idCotizacion, monto)
    
    alt Monto < 50% del Total
        Ctrl-->>UI: Error: Anticipo no cumple RN-KOK-02
    else Monto >= 50% del Total
        Ctrl->>Ped: crearPedidoConfirmado(datos, anticipo)
        Ctrl->>DB: guardarPedido(id, "ANTICIPO_PAGADO")
        Ctrl->>Comp: emitirBoletaAnticipo(datosFiscales)
        Comp-->>Ctrl: CDR_Aprobado_SUNAT
        Ctrl-->>UI: Confirmación exitosa + PDF Boleta + Orden Trabajo
    end
```

---

### 8.5. Diagrama de Arquitectura y Despliegue Físico (Reflejo de RNF)

```mermaid
flowchart TD
    subgraph Clientes["Entorno Cliente (Dispositivos Móviles / Tienda)"]
        NavegadorTaller["Navegador Móvil Taller / Chofer<br/>(Pantalla >= 360px - RNF-005)"]
        PCCaja["PC Escritorio Tienda / Caja<br/>(Chrome Navegador Web)"]
    end

    subgraph ServidorNginx["Servidor Web & Proxy Inverso"]
        Nginx["Nginx Gateway<br/>• Terminación TLS 1.3 (RNF-003)<br/>• Compresión Gzip (RNF-002)<br/>• Rate Limiting"]
    end

    subgraph ServidorApp["Servidor de Aplicaciones (Node.js / Python FastApi)"]
        API["Backend API REST<br/>• Autenticación JWT (RNF-004)<br/>• Arquitectura en Capas (RNF-007)<br/>• Pool de Conexiones DB"]
    end

    subgraph ServidorDatos["Servidor de Persistencia"]
        PostgreSQL[("Base de Datos Relacional<br/>PostgreSQL 16<br/>• Cifrado en reposo AES-256<br/>• Índices para T < 1.5s (RNF-001)")]
    end

    subgraph Externos["Servicios Externos"]
        SUNAT["Servidor SUNAT / OSE<br/>(Webservice SOAP/REST)"]
    end

    NavegadorTaller -->|"HTTPS :443 (TLS 1.3)"| Nginx
    PCCaja -->|"HTTPS :443 (TLS 1.3)"| Nginx
    Nginx -->|"Proxy Reverso HTTP Interno"| API
    API -->|"TCP / Cifrado Local"| PostgreSQL
    API -.->|"Envío de Comprobantes XML"| SUNAT
```

---

## 9. MATRIZ DE TRAZABILIDAD DE REQUISITOS (RTM - ESTRUCTURA FORMAL)

| Módulo | Necesidad Cruda | Regla de Negocio (RN) | Requisito Funcional (ISO 29148) | Requisito No Funcional (ISO 25010) | Diagrama DFD | Diagrama UML | Caso de Prueba / Verificación |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Cotización** | N-003 | RN-KOK-01 | **RF-001** | RNF-001 ($\le 1.5\text{s}$) | DFD 1.1 | CU-01, DS-01, Clases | CP-COT-01 (Cálculo exacto con mermas) |
| **Ventas / Caja** | N-001, N-002 | RN-KOK-02, RN-KOK-04 | **RF-002** | RNF-003 (TLS 1.3), RNF-004 | DFD 1.2 | CU-02, CU-03, DS-02 | CP-VTA-02 (Rechazo de anticipo < 50%) |
| **Producción** | N-004 | RN-KOK-02 | **RF-003** | RNF-005 (Móvil) | DFD 2.1 | CU-04, DA-03 | CP-PRD-01 (Generación de medidas de corte) |
| **Seguimiento** | N-006 | RN-KOK-02 | **RF-004**, **RF-006**| RNF-002 (Carga liviana) | DFD 2.0 | ME-01 (Estados), CU-08 | CP-TRK-01 (Transición correcta de estados) |
| **Almacén** | N-008 | RN-KOK-03 | **RF-007** | RNF-006 (Alta Disponibilidad)| DFD 4.1 | CU-07, DA-07 | CP-ALM-01 (Disparo de alerta stock < mínimo)|
| **Despacho** | N-005 | RN-KOK-05 | **RF-005** | RNF-005 (Responsive) | DFD 3.1 | CU-06, Despliegue | CP-DSP-01 (Validación de saldo antes de entrega)|

---

## 10. HOJA DE RUTA DE REDACCIÓN RECOMENDADA

1. **Fase Incepción (Completar Documentación Base):**  
   Incorporar la ficha de caso cerrada (Sección 2), la tabla de 8 necesidades (Sección 3) y el catálogo de Reglas de Negocio (Sección 4).
2. **Fase Elaboración 1 (Especificación ISO):**  
   Redactar las fichas detalladas de **RF-001 a RF-008** con la sintaxis obligatoria y la tabla de **RNF cuantificados**.
3. **Fase Elaboración 2 (Modelado de Procesos y Software):**  
   Insertar el DFD de Contexto (0.0), el DFD Nivel 0 (arquitectura core), y los diagramas UML (Casos de Uso, Secuencia, Estados y Despliegue).
4. **Fase Cierre (Trazabilidad RTM):**  
   Llenar la tabla RTM asegurando que ningún requisito funcional quede sin diagrama ni caso de prueba asociado.


---


<!-- ANEXO A: 00_INDICE_Y_ACUERDOS.md -->

# 00. ÍNDICE MAESTRO DE EVIDENCIAS, ACUERDOS Y CONVENCIONES
## Proyecto: KOKI-ERP/MES — Sistema de Gestión Integral para Mueblería Koki (Tacna, Perú)

**Asignatura:** Análisis de Sistemas — ESIS UNJBG (Periodo 2026-II)  
**Repositorio oficial:** `https://github.com/fbricenop/ANALISIS_SISTEMAS`  
**Criterio de Rúbrica cubierto:** **Criterio 5** (*Evidencias y documentación verificables correspondientes al análisis, acuerdos, convenciones y documentación complementaria*).

---

## 1. Índice Maestro del Expediente Final (`entregbles/`)

| Archivo | Contenido Principal | Criterio Rúbrica |
| :--- | :--- | :---: |
| `00_INDICE_Y_ACUERDOS.md` | Índice de evidencias, acta de acuerdos del equipo y convenciones técnicas | C5 |
| `01_CICLO_DE_VIDA_RUP.md` | Definición y justificación del ciclo de vida RUP (4 fases + hitos) | C6 |
| `02_EDT_WBS.md` | Estructura de Desglose del Trabajo (12 paquetes verificables + responsables) | C7 |
| `03_ESTIMACION_PUNTOS_FUNCION.md` | Conteo IFPUG (ILF, EIF, EI, EO, EQ, UFP, VAF, AFP y esfuerzo) | C8 |
| `04_ESTIMACION_TRES_PUNTOS_PERT.md` | Estimación PERT (O, M, P, E, σ, σ²) por paquete de trabajo | C9 |
| `05_PLANIFICACION_Y_RIESGOS.md` | Expediente integrado de planificación, matriz de riesgos y ajuste pesimista | C10 |
| `06_CRONOGRAMA_Y_BACKLOG_REFINEMENT.md` | Product Backlog, sesiones de Backlog Refinement, DoR/DoD y cronograma | C11 |
| `07_GOBERNANZA_CONFIGURACION_SCM.md` | Repositorio, ramas, commits, líneas base (`LB-01`..`LB-04`) y roles | C12 |
| `08_AUDITORIA_ISO_29110.md` | Autoevaluación frente al Perfil Básico ISO/IEC 29110 (`PM` y `SI`) | C13 |
| `09_GUION_EXPOSICION_4_PERSONAS.md` | Guion cronometrado para 4 expositores, diapositivas y banco de preguntas | C1–C4, C14–C20 |

---

## 2. Mapa de Evidencias Verificables en el Repositorio

| Tipo de Evidencia | Ruta Verificable en el Repositorio | Propósito |
| :--- | :--- | :--- |
| **Elicitación y entrevistas** | `PREGUNTAS DE ESTRATEGIA KOKI MUEBLES_.pdf`, `Analisis de Sistemas . INICIO-FIN .pdf` | Evidencias crudas (`E-01`) de necesidades del negocio (`N-001`..`N-008`). |
| **Especificación SRS & RTM** | `ESQUEMAS/ESQUEMA_MAESTRO_KOKI.md`, `ESQUEMAS/ESQUEMA_V2_ANALISIS_KOKI.md` | Requisitos ISO 29148 (`RF-001`..`RF-008`), ISO 25010 (`RNF-001`..`RNF-007`), `RN-KOK-01`..`05` y RTM. |
| **Modelado UML y DFD** | `DIAGRAMAS_DE_CLASE/*.drawio` y `Diagramas_KOKI_completo.pdf` | Casos de uso, actividades, secuencia por RF, clases, paquetes y despliegue. |
| **Guía metodológica** | `CONTEXTO/guia-diagramas-koki.md` | Estándares de modelado y balanceo DFD/UML. |
| **Prototipo MVP funcional** | `koki-erp/` (`src/domain/reglasNegocio.ts`, `src/domain/permisos.ts`, `src/data/store.ts`, `src/pages/*`) | Implementación verificable de `RF-001`..`RF-008`, `RN-KOK-01`..`05`, RBAC (`RNF-004`) y CRUD completo. |
| **Historial de versiones** | `git log` en `fbricenop/ANALISIS_SISTEMAS` | Trazabilidad de evolución desde documentación inicial hasta MVP compilado. |

---

## 3. Acta de Acuerdos del Equipo (4 Integrantes)

**Fecha de acuerdo:** Inicio de Fase de Incepción — Periodo 2026-II  
**Participantes y roles asignados:**

| Integrante | Rol Principal | Responsabilidades Clave |
| :--- | :--- | :--- |
| **Integrante 1** *(Reemplazar nombre)* | Líder de Proyecto (PM) & Gestor SCM | Ciclo de vida RUP, EDT/WBS, gobernanza de repositorio, líneas base e integración final. |
| **Integrante 2** *(Reemplazar nombre)* | Analista de Negocio & Requisitos (BA / PO) | Elicitación, SRS ISO 29148, Reglas `RN-KOK`, Puntos de Función y Backlog Refinement. |
| **Integrante 3** *(Reemplazar nombre)* | Arquitecto UML & Desarrollador Core (DEV-1) | Diagramas UML/DFD, Cotizador (`RF-001`), Caja (`RF-002`), Taller/Despiece (`RF-003`/`RF-004`) y RBAC. |
| **Integrante 4** *(Reemplazar nombre)* | Desarrollador Frontend, QA & Auditor (DEV-2 / QA) | Despacho (`RF-005`), Rastreo (`RF-006`), Inventario CRUD (`RF-007`), PERT/Riesgos y Auditoría ISO 29110. |

### Acuerdos Operativos del Equipo
1. **Reuniones de sincronización:** 2 sesiones semanales de 30 minutos (revisión de avance, impedimentos y *Backlog Refinement*).
2. **Validación cruzada (Peer Review):** Ningún entregable o módulo de código pasa a estado `HECHO` sin revisión de al menos otro integrante del equipo.
3. **Criterio de MVP ejecutable:** Para la fase de validación académica, el MVP (`koki-erp/`) opera con persistencia `localStorage` y datos semilla realistas para eliminar dependencias externas en vivo, manteniendo la arquitectura desacoplada lista para migrar a PostgreSQL/Supabase.
4. **Aislamiento de referencias:** Repositorios de referencia externos (`ESQUELETO_Ver_PIERO/`) se excluyen mediante `.gitignore` para no contaminar el historial ni el alcance del proyecto propio.

---

## 4. Convenciones Técnicas Adoptadas

| Elemento | Convención Oficial | Ejemplo |
| :--- | :--- | :--- |
| **Requisitos Funcionales** | `RF-XXX` bajo sintaxis ISO/IEC/IEEE 29148 | `RF-001` |
| **Requisitos No Funcionales** | `RNF-XXX` cuantificados bajo ISO/IEC 25010:2023 | `RNF-004` |
| **Reglas de Negocio** | `RN-KOK-XX` separadas de los requisitos | `RN-KOK-02` |
| **Paquetes de Trabajo (WBS)** | `PT-XX` numerados secuencialmente | `PT-06` |
| **Casos de Uso / Prueba** | `CU-XX` y `CP-MOD-XX` | `CU-02`, `CP-VTA-02` |
| **Commits (estándar adoptado)** | `tipo(alcance): descripción imperativa` | `feat(rbac): aplicar control por rol` |
| **Versionado / Líneas Base** | SemVer `vMAJOR.MINOR.PATCH` + `LB-XX` | `v1.0.0` (`LB-04`) |
| **Código fuente MVP** | TypeScript estricto + Astro + React + Tailwind v4 | `src/domain/reglasNegocio.ts` |


---


<!-- ANEXO B: 01_CICLO_DE_VIDA_RUP.md -->

# 01. DEFINICIÓN Y JUSTIFICACIÓN DEL CICLO DE VIDA DEL PROYECTO
## Proyecto: KOKI-ERP/MES — Mueblería Koki

**Criterio de Rúbrica cubierto:** **Criterio 6** (*Define y justifica el ciclo de vida del proyecto — Incepción, Elaboración, Construcción y Transición — en función del alcance, complejidad y riesgos*).

---

## 1. Modelo de Ciclo de Vida Seleccionado
Se adopta un **Ciclo de Vida Iterativo e Incremental basado en RUP (Rational Unified Process)** complementado con prácticas ágiles de **Scrum** (*Backlog Refinement* y Sprints cortos de 1 semana) para el desarrollo de **KOKI-ERP/MES**.

```mermaid
flowchart LR
    I["FASE 1: INCEPCIÓN<br/>(Semana 1)<br/>Alcance, SRS, Riesgos<br/>Hito: LCO"] --> E["FASE 2: ELABORACIÓN<br/>(Semana 2)<br/>UML/DFD, Arquitectura, PF/PERT<br/>Hito: LCA"]
    E --> C["FASE 3: CONSTRUCCIÓN<br/>(Semanas 3 y 4)<br/>Sprints MVP koki-erp + RBAC + CRUD<br/>Hito: IOC"]
    C --> T["FASE 4: TRANSICIÓN<br/>(Semana 5)<br/>Auditoría ISO 29110, QA y Entrega<br/>Hito: PR"]
```

---

## 2. Justificación Técnica (Alcance, Complejidad y Riesgos)

¿Por qué **RUP + iteraciones cortas** y no Cascada pura o Scrum sin documentación formal?

1. **Por el Alcance (Proceso Core transversal):**  
   El sistema abarca 8 requisitos funcionales (`RF-001` a `RF-008`) que cruzan 5 áreas operativas (Ventas, Caja, Taller/Corte, Almacén y Despacho) más un portal público para clientes. RUP permite cerrar el límite del sistema desde Incepción evitando *scope creep* (ej. dejando CNC automático y pagos internacionales fuera de alcance).
2. **Por la Complejidad de Reglas de Negocio:**  
   Existen reglas estrictas (`RN-KOK-01` fórmula paramétrica con merma y margen, `RN-KOK-02` bloqueo por anticipo `< 50%`, `RN-KOK-03` clasificación de retazos `> 0.50×0.50 m`, `RN-KOK-04` validación DNI/RUC SUNAT, `RN-KOK-05` bloqueo de entrega con saldo pendiente). Un enfoque puramente informal fallaría al no estabilizar primero el dominio y la arquitectura en **Elaboración**.
3. **Por la Mitigación Temprana de Riesgos:**  
   Un modelo en Cascada postergaría la validación hasta el final, exponiendo el proyecto a fallas críticas (rechazo de la fórmula de cotización, internet inestable en taller o descoordinación de estados). RUP ataca los riesgos arquitectónicos en Elaboración y entrega incrementos funcionales verificables en Construcción.

---

## 3. Detalle de Fases, Entregables e Hitos de Control

| Fase RUP | Objetivo Principal | Actividades Clave | Entregables Verificables | Hito y Criterio de Salida |
| :--- | :--- | :--- | :--- | :--- |
| **1. Incepción** | Comprender el negocio de Mueblería Koki y fijar la visión y alcance. | Entrevistas al dueño y taller (`E-01`), matriz de stakeholders (`ST-001`..`ST-007`), necesidades crudas (`N-001`..`N-008`), catálogo de reglas `RN-KOK` y SRS inicial. | Ficha de alcance, `ESQUEMA_MAESTRO_KOKI.md` (secciones 1–6), `00_INDICE_Y_ACUERDOS.md`. | **LCO (Objetivos del Ciclo de Vida):** Alcance cerrado, 8 RF y 7 RNF aprobados por el equipo. |
| **2. Elaboración** | Estabilizar la arquitectura, el modelado formal y el plan cuantitativo. | Diagramas DFD (0.0, 0, 1) y UML (CU, Secuencia, Actividades, Estados, Clases, Despliegue), Matriz RTM, EDT/WBS, conteo IFPUG (PF), PERT y Matriz de Riesgos. | Carpeta `DIAGRAMAS_DE_CLASE/`, `02_EDT_WBS.md`, `03_ESTIMACION_PUNTOS_FUNCION.md`, `04_ESTIMACION_TRES_PUNTOS_PERT.md`, `05_PLANIFICACION_Y_RIESGOS.md`. | **LCA (Arquitectura del Ciclo de Vida):** Arquitectura estable, trazabilidad 100% en RTM y plan de riesgos/esfuerzo aprobado. |
| **3. Construcción** | Desarrollar incrementalmente los módulos del MVP verificando cada regla de negocio. | Implementación en `koki-erp/` (Astro + React + TS): dominio y motor `RN-KOK-01..05`, Cotizador, Caja 50%, Taller/Despiece, Despacho, Almacén CRUD + Retazos, Rastreo y RBAC (`RNF-004`). | Código fuente en `koki-erp/`, build estático sin errores (`7 páginas`), sesiones de *Backlog Refinement*. | **IOC (Capacidad Operativa Inicial):** MVP compilado y ejecutable de punta a punta con todas las reglas `RN-KOK` activas. |
| **4. Transición** | Validar calidad, auditar procesos y preparar el cierre y sustentación. | Pruebas funcionales del flujo completo, control de configuración (`LB-04`), auditoría frente al perfil básico **ISO/IEC 29110** y preparación del guion de exposición. | `07_GOBERNANZA_CONFIGURACION_SCM.md`, `08_AUDITORIA_ISO_29110.md`, `09_GUION_EXPOSICION_4_PERSONAS.md` y repositorio limpio. | **PR (Lanzamiento del Producto):** Expediente completo subido al repositorio y demo lista para evaluación del jurado. |

---

## 4. Relación entre Fases y Distribución del Esfuerzo

Con base en la estimación PERT (`187.00 horas` esperadas, detalladas en `04_ESTIMACION_TRES_PUNTOS_PERT.md`):

| Fase RUP | Paquetes de Trabajo | Esfuerzo Esperado (E) | % del Proyecto |
| :--- | :---: | :---: | :---: |
| 1. Incepción | `PT-01`, `PT-02` | `26.66 h` | `14.3%` |
| 2. Elaboración | `PT-03`, `PT-04` | `36.66 h` | `19.6%` |
| 3. Construcción | `PT-05` a `PT-10` | `103.00 h` | `55.1%` |
| 4. Transición | `PT-11`, `PT-12` | `20.66 h` | `11.0%` |
| **TOTAL** | **12 paquetes** | **`187.00 h`** | **`100.0%`** |

*(Nota: la proporción 14% / 20% / 55% / 11% se alinea estrechamente con la distribución teórica recomendada por RUP: ~10–15% Incepción, ~20% Elaboración, ~55–60% Construcción y ~10–15% Transición.)*


---


<!-- ANEXO C: 02_EDT_WBS.md -->

# 02. ESTRUCTURA DE DESGLOSE DEL TRABAJO (EDT / WBS)
## Proyecto: KOKI-ERP/MES — Mueblería Koki

**Criterio de Rúbrica cubierto:** **Criterio 7** (*Presenta una EDT/WBS coherente, descompuesta en paquetes de trabajo verificables, con responsables e hitos*).

---

## 1. Diagrama Jerárquico de la EDT / WBS

```mermaid
flowchart TD
    ROOT["1.0 PROYECTO KOKI-ERP/MES<br/>Mueblería Koki (187 h)"]
    ROOT --> F1["1.1 Incepción<br/>(Hito LCO)"]
    ROOT --> F2["1.2 Elaboración<br/>(Hito LCA)"]
    ROOT --> F3["1.3 Construcción MVP<br/>(Hito IOC)"]
    ROOT --> F4["1.4 Transición y Cierre<br/>(Hito PR)"]

    F1 --> PT01["PT-01: Elicitación y Alcance"]
    F1 --> PT02["PT-02: Especificación SRS y RN"]

    F2 --> PT03["PT-03: Modelado DFD y UML"]
    F2 --> PT04["PT-04: Arquitectura, RTM y Planificación"]

    F3 --> PT05["PT-05: Base Técnica y Motor RN-KOK"]
    F3 --> PT06["PT-06: Cotizador (RF-001) y Caja (RF-002)"]
    F3 --> PT07["PT-07: Taller y Despiece (RF-003/004)"]
    F3 --> PT08["PT-08: Despacho, Rastreo y KPIs (RF-005/006/008)"]
    F3 --> PT09["PT-09: Almacén CRUD y Retazos (RF-007)"]
    F3 --> PT10["PT-10: Seguridad RBAC (RNF-004) y QA"]

    F4 --> PT11["PT-11: Auditoría ISO 29110 y SCM"]
    F4 --> PT12["PT-12: Demo Final y Sustentación"]
```

---

## 2. Diccionario de Paquetes de Trabajo Verificables

Cada paquete de trabajo (`PT-XX`) tiene un **entregable concreto**, un **criterio de verificación objetivo**, un **responsable único** (regla del 100% de responsabilidad) y un **hito asociado**.

| Código | Fase | Paquete de Trabajo | Entregable Verificable | Criterio de Aceptación / Verificación | Responsable | Hito |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: |
| **PT-01** | Incepción | Elicitación, entrevistas y delimitación del alcance | Actas de entrevista (`E-01`), matriz de stakeholders (`ST-001`..`07`) y ficha de alcance | 100% de stakeholders identificados; alcance In/Out Scope documentado | Integrante 2 (BA) | **H1 (LCO)** |
| **PT-02** | Incepción | Especificación SRS y Reglas de Negocio | `RF-001`..`RF-008` (ISO 29148), `RNF-001`..`RNF-007` (ISO 25010), `RN-KOK-01`..`05` | Todos los RF redactados con plantilla ISO 29148 y RNF con métricas medibles | Integrante 2 (BA) | **H1 (LCO)** |
| **PT-03** | Elaboración | Modelado DFD y UML completo | DFD (0.0, 0, 1) + UML (Casos de Uso, Secuencia, Actividades, Estados, Clases) en `DIAGRAMAS_DE_CLASE/` | Balanceo DFD verificado y 100% de RF cubiertos en diagramas | Integrante 3 (DEV-1) | **H2 (LCA)** |
| **PT-04** | Elaboración | Arquitectura, Matriz RTM y Planificación Cuantitativa | Diagrama de Despliegue, Matriz RTM, PF (IFPUG), PERT y Matriz de Riesgos | Cero requisitos huérfanos en RTM; fórmulas PF y PERT cuadradas | Integrante 1 (PM) | **H2 (LCA)** |
| **PT-05** | Construcción | Base técnica, dominio TS, motor `RN-KOK` y `localStorage` | Proyecto `koki-erp/`, `types.ts`, `reglasNegocio.ts`, `seed.ts`, `store.ts` | Motor de reglas compilando en TS estricto y datos semilla cargando en local | Integrante 3 (DEV-1) | **H3 (Sprint 1)** |
| **PT-06** | Construcción | Módulo Cotizador Paramétrico y Ventas/Caja 50% | Rutas `/cotizador` y `/caja` (`CotizadorApp.tsx`, `CajaApp.tsx`) | Calcula `RN-KOK-01` en vivo; rechaza anticipo `< 50%` (`RN-KOK-02`) y valida DNI/RUC (`RN-KOK-04`) | Integrante 3 (DEV-1) | **H3 (Sprint 1)** |
| **PT-07** | Construcción | Módulo Taller, Estados `ME-01` y Ficha de Despiece | Ruta `/taller` (`TallerApp.tsx`) | Avanza estados `ME-01` y permite añadir/eliminar/imprimir piezas de despiece | Integrante 3 (DEV-1) | **H4 (Sprint 2)** |
| **PT-08** | Construcción | Módulo Despacho, Rastreo Público y Dashboard | Rutas `/despacho`, `/rastreo` y `/` (`DespachoApp`, `RastreoApp`, `DashboardResumen`) | Bloquea entrega con saldo `> 0` (`RN-KOK-05`); rastreo público oculta montos internos | Integrante 4 (DEV-2) | **H4 (Sprint 2)** |
| **PT-09** | Construcción | Módulo Almacén CRUD completo y Control de Retazos | Ruta `/inventario` (`InventarioApp.tsx`) | Crear/editar/eliminar/buscar insumos, alertas stock mínimo y clasificación `> 0.50×0.50m` (`RN-KOK-03`) | Integrante 4 (DEV-2) | **H5 (IOC)** |
| **PT-10** | Construcción | Control de Acceso RBAC por rol y QA de compilación | `permisos.ts`, `BannerRBAC.tsx`, `Navbar.tsx` + build verificado | Los 4 roles ven/bloquean acciones según matriz `RNF-004`; `astro build` con 0 errores | Integrante 1 (PM) | **H5 (IOC)** |
| **PT-11** | Transición | Gobernanza SCM y Auditoría ISO/IEC 29110 | `07_GOBERNANZA_CONFIGURACION_SCM.md` y `08_AUDITORIA_ISO_29110.md` | Evidencias trazadas a commits reales y evaluación completa de procesos `PM` y `SI` | Integrante 4 (QA) | **H6 (PR)** |
| **PT-12** | Transición | Integración de expediente, demo en vivo y sustentación | Carpeta `entregbles/` completa + `09_GUION_EXPOSICION_4_PERSONAS.md` | Repositorio ordenado, demo probada y ensayo cronometrado por los 4 integrantes | Integrante 1 (PM) | **H6 (PR)** |

---

## 3. Hitos Principales del Proyecto

| ID Hito | Nombre del Hito | Semana Objetivo | Paquetes Cerrados | Línea Base |
| :---: | :--- | :---: | :---: | :---: |
| **H1** | Aprobación de Objetivos y Requisitos (LCO) | Semana 1 | `PT-01`, `PT-02` | `LB-01` |
| **H2** | Aprobación de Arquitectura y Planificación (LCA) | Semana 2 | `PT-03`, `PT-04` | `LB-02` |
| **H3** | Entrega Incremental 1: Flujo Comercial (Cotización + Caja) | Semana 3 | `PT-05`, `PT-06` | — |
| **H4** | Entrega Incremental 2: Producción y Logística | Semana 4 (mitad) | `PT-07`, `PT-08` | — |
| **H5** | Capacidad Operativa Inicial — MVP Compilado (IOC) | Semana 4 (fin) | `PT-09`, `PT-10` | `LB-03` |
| **H6** | Cierre, Auditoría ISO 29110 y Sustentación Final (PR) | Semana 5 | `PT-11`, `PT-12` | `LB-04` |


---


<!-- ANEXO D: 03_ESTIMACION_PUNTOS_FUNCION.md -->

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


---


<!-- ANEXO E: 04_ESTIMACION_TRES_PUNTOS_PERT.md -->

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


---


<!-- ANEXO F: 05_PLANIFICACION_Y_RIESGOS.md -->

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


---


<!-- ANEXO G: 06_CRONOGRAMA_Y_BACKLOG_REFINEMENT.md -->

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


---


<!-- ANEXO H: 07_GOBERNANZA_CONFIGURACION_SCM.md -->

# 07. GOBERNANZA DE CONFIGURACIÓN DE SOFTWARE (SCM)
## Proyecto: KOKI-ERP/MES — Mueblería Koki

**Criterio de Rúbrica cubierto:** **Criterio 12** (*Define gobernanza de configuración: repositorio, commits, ramas, control de versiones, líneas base y roles del equipo*).

---

## 1. Repositorio y Estructura de Elementos de Configuración (CI)
- **Repositorio oficial:** `https://github.com/fbricenop/ANALISIS_SISTEMAS.git`
- **Aislamiento de artefactos no versionables (`.gitignore`):**
  - `ESQUELETO_Ver_PIERO/` (repositorio molde externo excluido para evitar conflictos de submódulo).
  - `koki-erp/node_modules/`, `koki-erp/dist/`, `koki-erp/.astro/` (dependencias y compilados regenerables).
- **Elementos de Configuración controlados (CI):**
  - `ESQUEMAS/` — Especificación SRS, reglas `RN-KOK` y Matriz RTM.
  - `DIAGRAMAS_DE_CLASE/` — Modelos DFD y UML (`.drawio` y PDF).
  - `koki-erp/src/` — Código fuente del MVP (dominio, permisos RBAC, persistencia y vistas).
  - `entregbles/` — Expediente formal de gestión, estimaciones, riesgos, auditoría ISO 29110 y guion.

---

## 2. Estrategia de Ramas (GitHub Flow / Trunk-Based Adaptado)

```mermaid
gitGraph
   commit id: "6692319 Init"
   commit id: "efe0736 LB-01 SRS"
   commit id: "2cae5a9 LB-02 UML"
   branch feat/mvp-koki-erp
   commit id: "49ce250 MVP Core"
   commit id: "4ca9cd4 RBAC+CRUD"
   checkout main
   merge feat/mvp-koki-erp tag: "v0.9.0-LB03"
   branch docs/expediente-final
   commit id: "docs: expediente + ISO 29110"
   checkout main
   merge docs/expediente-final tag: "v1.0.0-LB04"
```

- **`main`:** rama protegida con estado siempre estable y compilable (donde se etiquetan las líneas base `LB-XX`).
- **`feat/<modulo>`:** nuevas funcionalidades (ej. `feat/cotizador-rn01`, `feat/rbac-permisos`, `feat/inventario-crud`).
- **`fix/<problema>`:** corrección de defectos detectados en QA.
- **`docs/<documento>`:** actualizaciones de análisis, diagramas y expediente final.
- **Política de integración:** Pull Request con revisión de al menos 1 par (`Integrante 1` o `Integrante 4`) y verificación de `npm.cmd run build` antes de fusionar a `main`.

---

## 3. Convención de Commits y Control de Versiones

### Estándar de Commits (*Conventional Commits*)
Formato obligatorio: `<tipo>(<alcance>): <descripción breve en imperativo>`
- `feat(caja): validar anticipo minimo 50% segun RN-KOK-02`
- `feat(rbac): restringir acciones por rol en Navbar y vistas`
- `fix(inventario): corregir clasificacion de retazos RN-KOK-03`
- `docs(expediente): agregar estimacion IFPUG, PERT y auditoria ISO 29110`

### Versionado Semántico (SemVer `vMAJOR.MINOR.PATCH`)
- `v0.1.0` — Documentación inicial y esquemas de requisitos (`LB-01`).
- `v0.5.0` — Diagramas UML/DFD completos (`LB-02`).
- `v0.9.0` — MVP `koki-erp/` funcional con `localStorage`, RBAC y CRUD completo (`LB-03`).
- `v1.0.0` — Expediente final completo + Auditoría ISO/IEC 29110 (`LB-04`).

---

## 4. Líneas Base (Baselines) y Trazabilidad a Commits Reales

| Línea Base | Tag Sugerido | Alcance Congelado | Commit Real Verificable en `git log` | Estado |
| :---: | :---: | :--- | :--- | :---: |
| **LB-01** | `v0.1.0-srs` | Elicitación, necesidades, RF/RNF y `ESQUEMA_V2` / `ESQUEMA_MAESTRO` | `efe0736` (*ESQUEMA V2: AMBAS UNIDAS*) | Aprobada |
| **LB-02** | `v0.5.0-uml` | Diagramas UML (`RF-01`..`RF-07`, clases, paquetes, despliegue) | `2cae5a9` (*Actualizacion del contexto y carga de diagramas de clase*) | Aprobada |
| **LB-03** | `v0.9.0-mvp` | MVP `koki-erp/` completo con `localStorage`, RBAC y CRUD inventario | `4ca9cd4` (*cambios en el CRUD y CONtrol de acceso real por rol*) | Aprobada |
| **LB-04** | `v1.0.0-final` | Expediente completo en `entregbles/` + Auditoría ISO 29110 + Guion | Commit final de cierre (`docs(entregbles): expediente final`) | En cierre |

> **Observación de mejora continua (Pensamiento Crítico — C18):** Al auditar el historial real de `git log`, se constató que durante las primeras iteraciones rápidas se realizaron commits directos sobre `main` con mensajes informales (`49ce250 funciona!`, `89ba67d huh`). Esta desviación se documenta formalmente en la auditoría ISO/IEC 29110 (`08_AUDITORIA_ISO_29110.md`) y se corrige adoptando la política de ramas, *Conventional Commits* y etiquetado de líneas base desde `LB-04`.

---

## 5. Roles y Responsabilidades en SCM (Equipo de 4 Personas)

| Rol SCM | Integrante | Responsabilidades |
| :--- | :--- | :--- |
| **Gestor de Configuración (CCB Lead)** | Integrante 1 (PM) | Administra ramas protegidas, aprueba fusiones a `main`, crea tags de líneas base (`LB-01`..`LB-04`). |
| **Responsable de Requisitos y Trazabilidad** | Integrante 2 (BA) | Controla cambios en `ESQUEMAS/` y verifica que todo PR referencie su `RF-XXX` / `HU-XX`. |
| **Responsable de Integración Técnica** | Integrante 3 (DEV-1) | Mantiene limpio `koki-erp/src/domain/` y valida que `astro build` pase sin errores. |
| **Responsable de Verificación y Auditoría** | Integrante 4 (QA) | Ejecuta pruebas de aceptación, verifica `.gitignore` y audita cumplimiento frente a ISO/IEC 29110. |


---


<!-- ANEXO I: 08_AUDITORIA_ISO_29110.md -->

# 08. AUDITORÍA DEL PROCESO FRENTE AL PERFIL BÁSICO ISO/IEC 29110
## Proyecto: KOKI-ERP/MES — Mueblería Koki

**Criterio de Rúbrica cubierto:** **Criterio 13** (*Evalúa el proceso del equipo frente al perfil básico de ISO/IEC 29110 y presenta evidencias verificables*).

---

## 1. Marco de Evaluación
El estándar **ISO/IEC 29110 (Perfil Básico para Pequeñas Entidades — VSE, hasta 25 personas)** se ajusta perfectamente a nuestro equipo de **4 integrantes** y evalúa dos procesos núcleo:
1. **PM (Project Management / Gestión de Proyectos):** `PM.1` Planificación, `PM.2` Ejecución del Plan, `PM.3` Evaluación y Control, `PM.4` Cierre.
2. **SI (Software Implementation / Implementación de Software):** `SI.1` Inicio, `SI.2` Análisis de Requisitos, `SI.3` Diseño Arquitectónico y Detallado, `SI.4` Construcción, `SI.5` Integración y Pruebas, `SI.6` Entrega del Producto.

**Escala de cumplimiento:** `Cumple (2 pts)` · `Parcial (1 pt)` · `No Cumple (0 pts)`.

---

## 2. Matriz de Auditoría — Proceso PM (Gestión de Proyectos)

| Actividad ISO 29110 | Producto de Trabajo Exigido | Evidencia Verificable en el Repositorio | Estado | Puntaje | Observación / Brecha |
| :---: | :--- | :--- | :---: | :---: | :--- |
| **PM.1** Planificación del Proyecto | Plan de Proyecto (alcance, ciclo de vida, EDT, estimaciones, riesgos, cronograma) | `entregbles/01_CICLO_DE_VIDA_RUP.md`, `02_EDT_WBS.md`, `03_ESTIMACION_PUNTOS_FUNCION.md`, `04_ESTIMACION_TRES_PUNTOS_PERT.md`, `05_PLANIFICACION_Y_RIESGOS.md` | **Cumple** | 2 / 2 | Planificación cuantitativa completa y triangulada (IFPUG vs PERT). |
| **PM.2** Ejecución del Plan | Registro de avances, seguimiento de tareas y actas de refinement | `entregbles/06_CRONOGRAMA_Y_BACKLOG_REFINEMENT.md`, `git log` (`10+ commits`) | **Cumple** | 2 / 2 | Seguimiento por Sprints e historial de commits verificable. |
| **PM.3** Evaluación y Control | Control de cambios, gestión de configuración y monitoreo de riesgos | `entregbles/07_GOBERNANZA_CONFIGURACION_SCM.md`, `.gitignore`, matriz de riesgos | **Parcial** | 1 / 2 | Brecha detectada: commits tempranos en `main` sin ramas ni mensajes *Conventional Commits* (`49ce250`, `89ba67d`). |
| **PM.4** Cierre del Proyecto | Registro de aceptación y expediente final organizado | `entregbles/00_INDICE_Y_ACUERDOS.md`, `entregbles/09_GUION_EXPOSICION_4_PERSONAS.md` | **Cumple** | 2 / 2 | Expediente consolidado y listo para sustentación. |
| | **Subtotal Proceso PM** | | **87.5%** | **7 / 8** | |

---

## 3. Matriz de Auditoría — Proceso SI (Implementación de Software)

| Actividad ISO 29110 | Producto de Trabajo Exigido | Evidencia Verificable en el Repositorio | Estado | Puntaje | Observación / Brecha |
| :---: | :--- | :--- | :---: | :---: | :--- |
| **SI.1** Inicio de Implementación | Plan de trabajo técnico y acuerdos de entorno | `koki-erp/README.md`, `koki-erp/package.json`, `00_INDICE_Y_ACUERDOS.md` | **Cumple** | 2 / 2 | Entorno reproducible con Astro + React + TS + `localStorage`. |
| **SI.2** Análisis de Requisitos | Especificación de Requisitos de Software (SRS) y trazabilidad | `ESQUEMAS/ESQUEMA_MAESTRO_KOKI.md` (`RF-001`..`008`, `RNF-001`..`007`, `RN-KOK-01`..`05`, RTM) | **Cumple** | 2 / 2 | Requisitos formalizados bajo ISO 29148 e ISO 25010. |
| **SI.3** Diseño Arquitectónico y Detallado | Diagramas UML/DFD, arquitectura de capas y modelo de dominio | `DIAGRAMAS_DE_CLASE/*.drawio`, `Diagramas_KOKI_completo.pdf`, `koki-erp/src/domain/types.ts` | **Cumple** | 2 / 2 | Separación clara entre dominio (`reglasNegocio.ts`, `permisos.ts`), datos (`store.ts`) y UI. |
| **SI.4** Construcción de Software | Componentes de software implementados conforme al diseño | `koki-erp/src/components/*` (Cotizador, Caja, Taller, Despacho, Inventario CRUD, Rastreo, Dashboard) | **Cumple** | 2 / 2 | Todas las reglas `RN-KOK-01`..`05` y `RNF-004` operativas. |
| **SI.5** Integración y Pruebas | Evidencia de compilación, pruebas funcionales y casos de prueba | Build verificado (`astro build` → 7 páginas, 0 errores) + verificación manual de flujo | **Parcial** | 1 / 2 | Brecha detectada: falta suite de pruebas unitarias automatizadas (`RNF-007` pide ≥ 70% cobertura en lógica de negocio). |
| **SI.6** Entrega del Producto | Producto empaquetado, repositorio limpio y guía de uso | `koki-erp/README.md`, `koki-erp/dist/`, carpeta `entregbles/` | **Cumple** | 2 / 2 | Producto ejecutable localmente en 2 comandos sin dependencias externas. |
| | **Subtotal Proceso SI** | | **91.7%** | **11 / 12** | |

---

## 4. Resultado Global de la Auditoría y Plan de Mejora Continua

- **Nivel de cumplimiento global ISO/IEC 29110 (Perfil Básico):** **`18 / 20 puntos` (`90.0%`)** — Nivel **Satisfactorio / Maduro para MVP académico**.
- **Fortalezas verificadas:** trazabilidad completa desde entrevista (`E-01`) → SRS → UML → Código MVP; motor de reglas de negocio puro y verificable; planificación cuantitativa sólida (IFPUG + PERT + Riesgos).
- **Plan de Acciones Correctivas (para pasar del 90% al 100% en v2):**

| ID Mejora | Brecha Detectada | Acción Correctiva Concreta | Responsable | Plazo |
| :---: | :--- | :--- | :--- | :---: |
| **MC-01** | Commits directos en `main` con mensajes informales (`PM.3`) | Activar protección de rama `main` en GitHub, exigir PR y aplicar *Conventional Commits* + tags `LB-XX`. | Integrante 1 (PM/SCM) | Inmediato (`LB-04`) |
| **MC-02** | Ausencia de tests unitarios automatizados (`SI.5` / `RNF-007`) | Implementar suite `node:test` / Vitest para los 6 casos de prueba RTM (`CP-COT-01`..`CP-DSP-01`) sobre `reglasNegocio.ts`. | Integrante 4 (QA) | Sprint v1.1 |
| **MC-03** | Persistencia limitada a un navegador (`localStorage`) | Reemplazar `src/data/store.ts` por adaptador API REST + PostgreSQL (Neon/Supabase) sin alterar la capa de dominio ni UI. | Integrante 3 (DEV-1) | Versión 2.0 |


---


<!-- ANEXO J: 09_GUION_EXPOSICION_4_PERSONAS.md -->

# 09. GUION DE EXPOSICIÓN FINAL (4 PERSONAS — 16 MINUTOS)
## Proyecto: KOKI-ERP/MES — Mueblería Koki (Tacna, Perú)

**Criterios de Rúbrica cubiertos:** C1–C4 (coherencia, análisis, conclusiones, respuestas) y C14–C20 (dominio técnico, voz, seguridad, tiempo equilibrado, pensamiento crítico, diseño visual y calidad de sustentación).

---

## 1. Distribución Equilibrada del Tiempo y Diapositivas

| Expositor | Bloque Temático | Tiempo | Diapositivas / Recurso Visual | Criterios Clave |
| :--- | :--- | :---: | :--- | :---: |
| **Integrante 1** (PM) | Problema, Alcance, Ciclo de Vida RUP y EDT/WBS | `00:00 – 04:00` (4 min) | Diap. 1–4 (Ficha, Flujo RUP, Diagrama WBS) | C1, C5, C6, C7 |
| **Integrante 2** (BA) | Puntos de Función (IFPUG), PERT, Riesgos y Backlog Refinement | `04:00 – 08:00` (4 min) | Diap. 5–8 (Tablas UFP/VAF, PERT, Matriz Riesgos, Sprints) | C2, C8, C9, C10, C11 |
| **Integrante 3** (DEV-1) | **Demo en vivo del MVP (`koki-erp/`)**: Flujo Core, `RN-KOK`, CRUD y RBAC | `08:00 – 12:00` (4 min) | Navegador en `http://localhost:4321` (sin diapositivas) | C2, C5, C14, C19 |
| **Integrante 4** (QA) | Gobernanza SCM (Git), Auditoría ISO/IEC 29110, Limitaciones y Conclusiones | `12:00 – 16:00` (4 min) | Diap. 9–12 (GitGraph, Tabla ISO 90%, Mejoras, Conclusiones) | C3, C12, C13, C18 |

> **Regla de oro (Criterio 20):** No leer las diapositivas. Las láminas deben llevar solo **diagramas, tablas con cifras clave y palabras guía**; el guion de abajo sirve como estructura hablada natural.

---

## 2. Guion Detallado por Integrante

### INTEGRANTE 1 — Contexto, Ciclo de Vida RUP y EDT/WBS (`00:00 – 04:00`)

- **[00:00 – 01:00 | Diap. 1–2: Problema y Alcance]**
  - *Apertura:* «Buenos días/tardes, señores miembros del jurado. Presentamos el expediente integral y el MVP de **KOKI-ERP/MES**, diseñado para **Mueblería Koki** en Tacna.»
  - *Problema evidenciado (`E-01`):* «En el levantamiento inicial identificamos 8 necesidades críticas: registros manuales en cuadernos, demoras e inconsistencias al cotizar muebles a medida, fichas de corte ambiguas para el carpintero y llamadas constantes de clientes preguntando por su pedido.»
  - *Límites claros:* «Delimitamos 8 Requisitos Funcionales bajo ISO 29148, 7 No Funcionales cuantificados bajo ISO 25010 y 5 Reglas de Negocio independientes (`RN-KOK-01` a `05`), dejando explícitamente fuera de alcance CNC automático y pasarelas internacionales.»

- **[01:00 – 02:30 | Diap. 3: Ciclo de Vida RUP (C6)]**
  - *Justificación:* «Elegimos un **ciclo de vida iterativo e incremental RUP** combinado con Sprints cortos de Scrum —y no Cascada pura— por tres razones: el proceso cruza 5 áreas operativas, existen reglas de negocio estrictas que exigen estabilizar la arquitectura antes de programar, y necesitábamos mitigar riesgos temprano.»
  - *Fases e hitos:* «Estructuramos las 4 fases: **Incepción** (14% del esfuerzo, hito LCO con SRS aprobado), **Elaboración** (20%, hito LCA con UML/DFD, RTM y estimaciones), **Construcción** (55%, hito IOC con el MVP compilado) y **Transición** (11%, hito PR con auditoría ISO 29110 y cierre).»

- **[02:30 – 04:00 | Diap. 4: EDT / WBS (C7)]**
  - *Desglose:* «Nuestra EDT descompone el proyecto en **12 paquetes de trabajo verificables (`PT-01` a `PT-12`)**, cada uno con entregable concreto, criterio de aceptación, hito y un único responsable entre los 4 integrantes.»
  - *Pase a Integrante 2:* «Sobre estos 12 paquetes aplicamos nuestras estimaciones cuantitativas. Le doy el pase a [Nombre Integrante 2].»

---

### INTEGRANTE 2 — Estimaciones (IFPUG + PERT), Riesgos y Backlog (`04:00 – 08:00`)

- **[04:00 – 05:15 | Diap. 5: Puntos de Función IFPUG (C8)]**
  - *Conteo:* «Para estimar el tamaño funcional del subconjunto priorizado (`RF-001` a `RF-008`), aplicamos **Puntos de Función IFPUG**. Identificamos 6 archivos lógicos internos (`ILF = 42`), 1 interfaz externa con SUNAT/OSE (`EIF = 5`), 9 entradas (`EI = 31`), 6 salidas con lógica derivada (`EO = 29`) y 4 consultas (`EQ = 12`), sumando **119 Puntos de Función Sin Ajustar (UFP)**.»
  - *Ajuste:* «Evaluando las 14 características generales del sistema obtuvimos un `TDI = 42`, dando un factor `VAF = 1.07` y **127.33 Puntos de Función Ajustados (AFP)**. Con una productividad de `1.45 h/PF` para nuestro stack web moderno, el esfuerzo estimado es de **184.63 horas-persona**.»

- **[05:15 – 06:20 | Diap. 6: Estimación de Tres Puntos PERT (C9)]**
  - *Resultados:* «En paralelo, estimamos cada uno de los 12 paquetes de la EDT mediante **PERT (Optimista, Más Probable y Pesimista)**. Obtuvimos un tiempo esperado total de **187.00 horas**, con una desviación estándar global de **6.26 horas** —lo que da un intervalo de confianza al 95% entre `174.48` y `199.52 horas`.»
  - *Triangulación:* «Noten que IFPUG (`184.63 h`) y PERT (`187.00 h`) convergen con una diferencia de solo **1.27%**, validando la consistencia de nuestra planificación.»

- **[06:20 – 07:15 | Diap. 7: Riesgos y Ajuste Pesimista (C10)]**
  - *Integración:* «Cuantificamos 6 riesgos críticos mediante valor esperado ($EMV = p \times I$), obteniendo una **reserva de contingencia de 26.50 horas**. Sumada a la línea base PERT, fija nuestro plan aprobado en **213.50 horas (~4.5 semanas)**, cubierto por un cronograma de 5 semanas (240 h de capacidad del equipo).»
  - *Decisión clave:* «El mayor riesgo (`R-02`, caída de BD externa o SUNAT en demo) fue mitigado desacoplando el MVP con `localStorage` y comprobante mock SUNAT.»

- **[07:15 – 08:00 | Diap. 8: Backlog Refinement y Cronograma (C11)]**
  - *Seguimiento:* «Ordenamos el trabajo en 8 historias *Must/Should* y ejecutamos **2 sesiones formales de Backlog Refinement**: en la primera descompusimos Caja (`HU-02`) separando el OSE real a v2; en la segunda elevamos el **RBAC real (`HU-07`)** y el **CRUD completo de almacén (`HU-06`)** a prioridad *Must*.»
  - *Pase a Integrante 3:* «Ahora [Nombre Integrante 3] demostrará estas reglas funcionando en vivo en nuestro MVP.»

---

### INTEGRANTE 3 — Demo en Vivo del MVP `koki-erp/` (`08:00 – 12:00`)

*(Preparación previa: tener `http://localhost:4321` abierto en Chrome y haber presionado "Demo" antes de empezar para partir con datos limpios.)*

- **[08:00 – 09:00 | Inicio + `/cotizador` (`RF-001`, `RN-KOK-01`)]**
  - Mostrar los 4 KPIs del Dashboard (`RF-008`) y entrar a **`/cotizador`**.
  - Cambiar planchas/merma/margen y mostrar el cálculo instantáneo de `RN-KOK-01` + el anticipo mínimo del 50%. Guardar una cotización rápida (ej. *Cliente: Ana Torres, DNI: 71234567*).

- **[09:00 – 10:00 | `/caja` (`RF-002`, `RN-KOK-02`, `RN-KOK-04`)]**
  - Seleccionar la cotización recién creada.
  - **Prueba negativa en vivo (impresiona al jurado):** poner un anticipo menor al 50% (ej. `S/ 100`) y presionar el botón → **el sistema bloquea la operación citando `RN-KOK-02`**.
  - Corregir al 50%, elegir Boleta/Yape y crear el pedido → mostrar que genera `PED-...`, `OT-...`, comprobante mock y código de rastreo `KOKI-XXXX`.

- **[10:00 – 11:00 | `/taller` (`RF-003`/`004`) + `/despacho` (`RF-005`, `RN-KOK-05`)]**
  - En **`/taller`**, avanzar el pedido en el Kanban hasta `Listo para Despacho` y mostrar la **Ficha Técnica de Despiece** editable e imprimible.
  - En **`/despacho`**, marcar *Salir a ruta* e intentar *Confirmar entrega* con saldo pendiente → **el sistema bloquea citando `RN-KOK-05`**. Luego pulsar *Cobrar saldo* y confirmar la entrega exitosamente.

- **[11:00 – 12:00 | `/inventario` (CRUD + `RN-KOK-03`) + RBAC (`RNF-004`) + `/rastreo` (`RF-006`)]**
  - En **`/inventario`**, mostrar alertas de stock mínimo, crear/editar un insumo rápido y registrar un retazo (`0.80 × 0.60 m` → `RETAZO_REAPROVECHABLE`).
  - **Demostración de RBAC (`RNF-004`):** cambiar el selector superior de `Admin` a `Transportista` → mostrar los **candados en el Navbar** y el banner de modo solo lectura en `/inventario`.
  - Cerrar en **`/rastreo`** consultando `KOKI-2026` (vista pública sin datos financieros).
  - *Pase a Integrante 4:* «Con el MVP validado, [Nombre Integrante 4] presentará nuestra gobernanza de configuración, auditoría ISO 29110 y conclusiones.»

---

### INTEGRANTE 4 — Gobernanza SCM, Auditoría ISO/IEC 29110 y Conclusiones (`12:00 – 16:00`)

- **[12:00 – 13:15 | Diap. 9: Gobernanza de Configuración SCM (C12)]**
  - «Todo el proyecto está versionado en `fbricenop/ANALISIS_SISTEMAS`. Definimos los elementos de configuración controlados (`ESQUEMAS/`, `DIAGRAMAS_DE_CLASE/`, `koki-erp/src/`, `entregbles/`) y aislamos referencias externas y `node_modules` mediante `.gitignore`.»
  - «Establecimos **4 Líneas Base trazables a commits reales**: `LB-01` Requisitos (`efe0736`), `LB-02` Diagramas UML (`2cae5a9`), `LB-03` MVP con RBAC y CRUD (`4ca9cd4`) y `LB-04` Expediente Final (`v1.0.0`), junto con política de ramas `feat/*` y *Conventional Commits*.»

- **[13:15 – 14:45 | Diap. 10–11: Auditoría ISO/IEC 29110 y Pensamiento Crítico (C13, C18)]**
  - «Auditamos nuestro propio proceso frente al **Perfil Básico de ISO/IEC 29110**, ideal para equipos pequeños de 4 personas. Obtuvimos **87.5% en Gestión de Proyectos (`PM`: 7/8)** y **91.7% en Implementación de Software (`SI`: 11/12)**, logrando un **90.0% global**.»
  - *Autocrítica con evidencia (Criterio 18):* «Con honestidad técnica, detectamos dos brechas reales: en `PM.3`, algunos commits iniciales se hicieron directo en `main` con mensajes informales (`funciona!`, `huh`); y en `SI.5`, aún debemos automatizar las pruebas unitarias para alcanzar el 70% de cobertura del `RNF-007`. Ambas tienen acciones correctivas concretas en nuestro plan de mejora (`MC-01` a `MC-03`).»

- **[14:45 – 16:00 | Diap. 12: Conclusiones (C3)]**
  - «En conclusión:
    1. **Alineación a objetivos:** logramos trazabilidad completa desde la entrevista en Mueblería Koki hasta un MVP ejecutable que hace cumplir las 5 reglas de negocio críticas (`RN-KOK-01`..`05`).
    2. **Rigor de planificación:** la convergencia entre IFPUG (`184.63 h`) y PERT (`187.00 h`), integrada con nuestra reserva de riesgos (`+26.50 h`), demuestra control cuantitativo real del proyecto.
    3. **Escalabilidad:** aunque el MVP usa `localStorage` para garantizar resiliencia en validación, la separación de capas permite migrar `store.ts` a PostgreSQL y OSE SUNAT sin reescribir la lógica de negocio ni las interfaces.»
  - *Cierre:* «Muchas gracias por su atención. Quedamos atentos a sus preguntas.»

---

## 3. Banco de Preguntas Probables del Jurado (Criterios 4, 16 y 18)

1. **¿Por qué usaron `localStorage` en el MVP si su diagrama de despliegue especifica PostgreSQL 16?**  
   *Respuesta:* Fue una decisión deliberada de mitigación del riesgo `R-02` (caída de red/credenciales en demo). Como la lógica de negocio (`reglasNegocio.ts`, `permisos.ts`) está desacoplada de la capa de persistencia (`store.ts`), migrar a PostgreSQL/API REST en v2 solo requiere sustituir `store.ts` sin tocar las reglas ni la UI.
2. **¿Cómo justifican su tasa de productividad de `1.45 h/PF` en Puntos de Función?**  
   *Respuesta:* Considera que el MVP usa un stack moderno de alta productividad (Astro + React + Tailwind + TypeScript) sin costo de infraestructura/DevOps en esta fase y reutilizando componentes; además, se trianguló contra la estimación PERT independiente (`187 h`), dando una diferencia de solo `1.27%`.
3. **¿Qué pasa si ocurren simultáneamente sus riesgos más graves?**  
   *Respuesta:* En nuestro escenario pesimista ajustado (`05_PLANIFICACION_Y_RIESGOS.md`), si se materializan los 3 mayores riesgos (`R-02`, `R-01`, `R-06` = `+40 h`), el esfuerzo sube a `227 h`, aún absorbible dentro de las 5 semanas (`240 h` de capacidad del equipo) gracias al buffer planificado.
4. **¿Por qué no incluyeron integración real con SUNAT en el MVP?**  
   *Respuesta:* Porque emitir comprobantes reales exige certificado digital tributario y credenciales SOL/OSE de la empresa; en el MVP implementamos la validación estricta de `RN-KOK-04` (DNI 8 / RUC 11 según Boleta/Factura) y el contrato de respuesta CDR simulado listo para conectar un OSE en producción.
5. **¿Qué diferencia hay entre un Requisito Funcional y una Regla de Negocio en su sistema?**  
   *Respuesta:* El `RF` define *qué hace el software* (ej. `RF-002` registrar anticipo), mientras que la `RN` es la *política organizacional* que restringe esa acción (`RN-KOK-02`: no iniciar fabricación si el anticipo es menor al 50%). Por eso las implementamos en un módulo puro independiente (`reglasNegocio.ts`).
6. **En su auditoría ISO 29110 sacaron 90%, ¿por qué no 100%?**  
   *Respuesta:* Porque auditamos evidencias reales del repositorio, no ideales en papel. Identificamos 2 brechas reales (`PM.3` por commits iniciales directos a `main` y `SI.5` por falta de tests unitarios automatizados) y definimos el plan correctivo `MC-01`..`MC-03` para cerrarlas.


---
