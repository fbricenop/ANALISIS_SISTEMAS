Feature: Cotización Humana con Precio Sugerido y Nota Técnica (HU-002 / RF-02 / RN-03)
  Como cotizador humano
  Quiero evaluar solicitudes pendientes, consultar el cálculo paramétrico y registrar el precio final
  Para entregar presupuestos precisos, consistentes y auditables al cliente

  Scenario: Respuesta exitosa de cotización fijando precio final mayor a cero
    Given que existe la solicitud "SOL-2026-014" en estado "PENDIENTE" con precio sugerido de S/ 1180.00
    When el cotizador fija el precio final en S/ 1250.00 con la nota "Incluye correderas cierre suave"
    Then el sistema actualiza el estado de "SOL-2026-014" a "COTIZADA"
    And almacena el precio final como Decimal(10,2) igual a 1250.00

  Scenario Outline: Rechazo de cotización por precio final inválido o nota vacía
    Given que existe la solicitud "SOL-2026-015" en estado "PENDIENTE"
    When el cotizador intenta guardar precio final "<precio>" con nota "<nota>"
    Then el sistema bloquea la operación
    And mantiene la solicitud en estado "PENDIENTE"
    And presenta el error "<error>"

    Examples:
      | precio | nota                 | error                                            |
      | 0      | Precio promocional   | El precio final debe ser estrictamente mayor a 0 |
      | -450   | Ajuste por descuento | El precio final no puede ser negativo            |
      | 980.50 | (vacía)              | Debe incluir una nota técnica justificativa      |
