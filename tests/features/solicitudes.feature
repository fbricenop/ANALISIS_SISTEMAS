Feature: Registro de Solicitud de Cotización con Imagen Referencial (HU-001 / RF-01 / RN-01)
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
