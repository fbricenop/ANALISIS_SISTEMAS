/**
 * Modelo de Dominio — KOKI-ERP/MES
 * Alineado a ESQUEMA_MAESTRO_KOKI.md (RF-001..RF-008 y RN-KOK-01..RN-KOK-05)
 */

export type RolUsuario =
  | 'ADMIN'
  | 'VENDEDOR_CAJA'
  | 'CARPINTERO'
  | 'TRANSPORTISTA'

export interface Usuario {
  id: string
  nombre: string
  rol: RolUsuario
  email: string
}

export interface Cliente {
  id: string
  documento: string // DNI (8 dígitos) o RUC (11 dígitos)
  tipoDocumento: 'DNI' | 'RUC'
  nombreRazonSocial: string
  telefono: string
  direccion: string
}

export type EstadoPedido =
  | 'COTIZADO'
  | 'ANTICIPO_PAGADO'
  | 'EN_DISENO_DESPIECE'
  | 'EN_CORTE'
  | 'EN_TALLER_ARMADO'
  | 'LISTO_DESPACHO'
  | 'EN_RUTA_ENTREGA'
  | 'ENTREGADO_LIQUIDADO'
  | 'CANCELADO'

export type MedioPago = 'EFECTIVO' | 'YAPE' | 'PLIN' | 'TRANSFERENCIA' | 'TARJETA'
export type TipoComprobante = 'BOLETA' | 'FACTURA'

export interface ParametrosCotizacionInput {
  altoCm: number
  anchoCm: number
  fondoCm: number
  cantidadPlanchas: number
  costoPlancha: number
  porcMerma: number // ej. 12 => 12%
  costoHerrajes: number
  costoAdicionales: number // luces LED, vidrios, cantos especiales
  costoManoObra: number
  porcMargenGanancia: number // ej. 30 => 30%
}

export interface ResultadoCotizacion {
  costoPlanchasConMerma: number
  costoTotalProduccion: number
  margenGananciaMonto: number
  precioVenta: number
  anticipoMinimo50: number
}

export interface Cotizacion {
  id: string
  codigo: string // COT-2026-0001
  clienteId: string
  clienteNombre: string
  clienteDocumento: string
  tipoMueble: string
  colorMelamina: string
  parametros: ParametrosCotizacionInput
  resultado: ResultadoCotizacion
  creadoEn: string
  validaHasta: string // 15 días según ME-01
  convertidaAPedidoId?: string
}

export interface PiezaDespiece {
  id: string
  nombre: string // ej. "Lateral izquierdo", "Puerta"
  cantidad: number
  largoCm: number
  anchoCm: number
  canto: string // ej. "4 lados", "1 largo"
}

export interface OrdenTrabajo {
  id: string
  codigo: string // OT-2026-0001
  pedidoId: string
  responsableCarpintero?: string
  piezas: PiezaDespiece[]
  notasTecnicas: string
  creadaEn: string
}

export interface PagoComprobante {
  id: string
  pedidoId: string
  concepto: 'ANTICIPO' | 'SALDO_FINAL' | 'ABONO'
  monto: number
  medioPago: MedioPago
  tipoComprobante: TipoComprobante
  serieNumero: string // B001-000001 / F001-000001
  documentoCliente: string
  estadoSunat: 'VALIDADO_MOCK' | 'PENDIENTE'
  fecha: string
}

export interface HistorialEstado {
  estado: EstadoPedido
  fecha: string
  responsable: string
  nota?: string
}

export interface Pedido {
  id: string
  codigo: string // PED-2026-0001
  codigoSeguimiento: string // KOKI-8421 (consulta pública RF-006)
  cotizacionId: string
  clienteId: string
  clienteNombre: string
  clienteDocumento: string
  clienteDireccion: string
  clienteTelefono: string
  tipoMueble: string
  volumenM3: number
  montoTotal: number
  montoPagado: number
  saldoPendiente: number
  estado: EstadoPedido
  fechaCreacion: string
  fechaEntregaEstimada: string
  ordenTrabajo?: OrdenTrabajo
  pagos: PagoComprobante[]
  historial: HistorialEstado[]
}

export type CategoriaInsumo = 'MELAMINA' | 'HERRAJES' | 'ILUMINACION' | 'ACABADOS'
export type ClasificacionRetazo = 'RETAZO_REAPROVECHABLE' | 'MERMA_DESECHO'

export interface MaterialInsumo {
  id: string
  codigo: string
  descripcion: string
  categoria: CategoriaInsumo
  unidad: string
  precioCosto: number
  stockActual: number
  stockMinimo: number
}

export interface Retazo {
  id: string
  materialDescripcion: string
  largoM: number
  anchoM: number
  clasificacion: ClasificacionRetazo
  origenOrdenCodigo?: string
  registradoEn: string
}
