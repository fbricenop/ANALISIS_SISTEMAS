Feature: Conversión de Cotización a Pedido, Orden de Taller y UUID (HU-003 / RF-03 / RN-02)
  Como vendedor o cajera de tienda
  Quiero convertir solicitudes cotizadas con anticipo >= 50% en pedidos y órdenes de taller
  Para iniciar la fabricación y entregar el código de rastreo al cliente

  Scenario: Conversión exitosa de solicitud cotizada a pedido y orden EN_ESPERA
    Given que la solicitud "SOL-2026-014" se encuentra en estado "COTIZADA" por S/ 1250.00
    When el vendedor confirma la conversión registrando un adelanto de S/ 625.00 vía "Yape"
    Then el sistema crea el Pedido con saldo pendiente de S/ 625.00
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
      | codigo       | estado_actual | mensaje_error                                         |
      | SOL-2026-001 | PENDIENTE     | La solicitud aún no ha sido cotizada por el cotizador |
      | SOL-2026-004 | RECHAZADA     | No se puede enviar a taller una solicitud rechazada   |
      | SOL-2026-009 | EN_CONTRATO   | La solicitud ya fue convertida previamente en pedido  |
