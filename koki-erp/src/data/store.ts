/**
 * Capa de persistencia localStorage para KOKI-ERP/MES
 * Permite ejecutar el MVP 100% en el navegador con datos semilla realistas
 * y mantener la puerta abierta a conectar un backend/BD en el futuro.
 */

import type {
  Cotizacion,
  EstadoPedido,
  MaterialInsumo,
  MedioPago,
  OrdenTrabajo,
  PagoComprobante,
  ParametrosCotizacionInput,
  Pedido,
  PiezaDespiece,
  Retazo,
  TipoComprobante,
  Usuario,
} from '../domain/types'
import {
  calcularCotizacionParametrica,
  clasificarRetazo,
  validarAnticipoObligatorio,
  validarDocumentoFiscal,
  validarLiquidacionEntrega,
} from '../domain/reglasNegocio'
import {
  COTIZACIONES_INICIALES,
  INSUMOS_INICIALES,
  PEDIDOS_INICIALES,
  RETAZOS_INICIALES,
  USUARIOS_DEMO,
} from './seed'

const STORAGE_KEY = 'koki_erp_mvp_state_v1'
const USER_KEY = 'koki_erp_mvp_usuario_v1'

export interface KokiState {
  cotizaciones: Cotizacion[]
  pedidos: Pedido[]
  insumos: MaterialInsumo[]
  retazos: Retazo[]
}

function getInitialState(): KokiState {
  return {
    cotizaciones: structuredClone(COTIZACIONES_INICIALES),
    pedidos: structuredClone(PEDIDOS_INICIALES),
    insumos: structuredClone(INSUMOS_INICIALES),
    retazos: structuredClone(RETAZOS_INICIALES),
  }
}

export function cargarEstado(): KokiState {
  if (typeof window === 'undefined') return getInitialState()
  try {
    const raw = window.localStorage.getItem(STORAGE_KEY)
    if (!raw) {
      const initial = getInitialState()
      window.localStorage.setItem(STORAGE_KEY, JSON.stringify(initial))
      return initial
    }
    return JSON.parse(raw) as KokiState
  } catch {
    return getInitialState()
  }
}

export function guardarEstado(state: KokiState): void {
  if (typeof window === 'undefined') return
  window.localStorage.setItem(STORAGE_KEY, JSON.stringify(state))
  window.dispatchEvent(new CustomEvent('koki:state-updated'))
}

export function reiniciarDatosDemo(): KokiState {
  const initial = getInitialState()
  guardarEstado(initial)
  return initial
}

export function obtenerUsuarioActivo(): Usuario {
  if (typeof window === 'undefined') return USUARIOS_DEMO[0]
  const savedId = window.localStorage.getItem(USER_KEY)
  return USUARIOS_DEMO.find((u) => u.id === savedId) ?? USUARIOS_DEMO[0]
}

export function cambiarUsuarioActivo(userId: string): Usuario {
  const user = USUARIOS_DEMO.find((u) => u.id === userId) ?? USUARIOS_DEMO[0]
  if (typeof window !== 'undefined') {
    window.localStorage.setItem(USER_KEY, user.id)
    window.dispatchEvent(new CustomEvent('koki:user-updated'))
  }
  return user
}

function ahoraTexto(): string {
  const d = new Date()
  const fecha = d.toISOString().slice(0, 10)
  const hora = d.toTimeString().slice(0, 5)
  return `${fecha} ${hora}`
}

function hoyISO(): string {
  return new Date().toISOString().slice(0, 10)
}

function sumarDiasISO(dias: number): string {
  const d = new Date()
  d.setDate(d.getDate() + dias)
  return d.toISOString().slice(0, 10)
}

/** RF-001: Crear y guardar cotización paramétrica (aplica RN-KOK-01) */
export function crearCotizacionLocal(input: {
  clienteNombre: string
  clienteDocumento: string
  tipoMueble: string
  colorMelamina: string
  parametros: ParametrosCotizacionInput
}): Cotizacion {
  const state = cargarEstado()
  const resultado = calcularCotizacionParametrica(input.parametros)
  const num = String(state.cotizaciones.length + 1).padStart(4, '0')
  const nueva: Cotizacion = {
    id: `cot-${Date.now()}`,
    codigo: `COT-${new Date().getFullYear()}-${num}`,
    clienteId: `cli-${Date.now()}`,
    clienteNombre: input.clienteNombre.trim(),
    clienteDocumento: input.clienteDocumento.trim(),
    tipoMueble: input.tipoMueble.trim(),
    colorMelamina: input.colorMelamina.trim(),
    parametros: input.parametros,
    resultado,
    creadoEn: hoyISO(),
    validaHasta: sumarDiasISO(15),
  }
  state.cotizaciones.unshift(nueva)
  guardarEstado(state)
  return nueva
}

/**
 * RF-002 + RF-003: Registrar anticipo >= 50% (RN-KOK-02), emitir comprobante (RN-KOK-04),
 * crear Pedido + Orden de Trabajo con despiece inicial y descontar planchas (RF-007).
 */
export function registrarAnticipoYCrearPedido(input: {
  cotizacionId: string
  montoAnticipo: number
  medioPago: MedioPago
  tipoComprobante: TipoComprobante
  documentoCliente: string
  clienteDireccion: string
  clienteTelefono: string
  fechaEntregaEstimada: string
  insumoMelaminaId?: string
}): { ok: true; pedido: Pedido } | { ok: false; error: string } {
  const state = cargarEstado()
  const cot = state.cotizaciones.find((c) => c.id === input.cotizacionId)
  if (!cot) return { ok: false, error: 'Cotización no encontrada.' }
  if (cot.convertidaAPedidoId) {
    return { ok: false, error: 'Esta cotización ya fue convertida en pedido.' }
  }

  // RN-KOK-02: Anticipo obligatorio >= 50%
  const valAnticipo = validarAnticipoObligatorio(
    cot.resultado.precioVenta,
    input.montoAnticipo
  )
  if (!valAnticipo.valido) {
    return { ok: false, error: valAnticipo.mensaje! }
  }

  // RN-KOK-04: Validación documento fiscal SUNAT
  const valDoc = validarDocumentoFiscal(
    input.tipoComprobante,
    input.documentoCliente
  )
  if (!valDoc.valido) {
    return { ok: false, error: valDoc.mensaje! }
  }

  const usuario = obtenerUsuarioActivo()
  const numPed = String(state.pedidos.length + 1).padStart(4, '0')
  const prefijo = input.tipoComprobante === 'FACTURA' ? 'F001' : 'B001'
  const serieNumero = `${prefijo}-${String(Math.floor(100000 + Math.random() * 899999))}`
  const pedidoId = `ped-${Date.now()}`
  const montoPagado = Math.min(cot.resultado.precioVenta, Number(input.montoAnticipo))
  const saldoPendiente = Math.max(
    0,
    Math.round((cot.resultado.precioVenta - montoPagado) * 100) / 100
  )

  const pago: PagoComprobante = {
    id: `pag-${Date.now()}`,
    pedidoId,
    concepto: 'ANTICIPO',
    monto: montoPagado,
    medioPago: input.medioPago,
    tipoComprobante: input.tipoComprobante,
    serieNumero,
    documentoCliente: input.documentoCliente.trim(),
    estadoSunat: 'VALIDADO_MOCK',
    fecha: hoyISO(),
  }

  const p = cot.parametros
  const piezasBase: PiezaDespiece[] = [
    {
      id: `pz-${Date.now()}-1`,
      nombre: 'Lateral exterior',
      cantidad: 2,
      largoCm: p.altoCm,
      anchoCm: p.fondoCm,
      canto: '1 largo',
    },
    {
      id: `pz-${Date.now()}-2`,
      nombre: 'Tapa superior / base',
      cantidad: 2,
      largoCm: Math.max(20, p.anchoCm - 3.6),
      anchoCm: p.fondoCm,
      canto: '1 largo',
    },
    {
      id: `pz-${Date.now()}-3`,
      nombre: 'Puerta / frente principal',
      cantidad: 2,
      largoCm: Math.max(20, p.altoCm - 4),
      anchoCm: Math.max(20, Math.round((p.anchoCm / 2) * 10) / 10),
      canto: '4 lados (2mm)',
    },
    {
      id: `pz-${Date.now()}-4`,
      nombre: 'Repisa interna',
      cantidad: 3,
      largoCm: Math.max(20, p.anchoCm - 4),
      anchoCm: Math.max(15, p.fondoCm - 5),
      canto: '1 largo',
    },
  ]

  const ordenTrabajo: OrdenTrabajo = {
    id: `ot-${Date.now()}`,
    codigo: `OT-${new Date().getFullYear()}-${numPed}`,
    pedidoId,
    responsableCarpintero: 'Por asignar',
    piezas: piezasBase,
    notasTecnicas: `Melamina: ${cot.colorMelamina}. Planchas estimadas: ${p.cantidadPlanchas}.`,
    creadaEn: hoyISO(),
  }

  const volumenM3 =
    Math.round(((p.altoCm * p.anchoCm * p.fondoCm) / 1_000_000) * 100) / 100

  const pedido: Pedido = {
    id: pedidoId,
    codigo: `PED-${new Date().getFullYear()}-${numPed}`,
    codigoSeguimiento: `KOKI-${Math.floor(1000 + Math.random() * 9000)}`,
    cotizacionId: cot.id,
    clienteId: cot.clienteId,
    clienteNombre: cot.clienteNombre,
    clienteDocumento: input.documentoCliente.trim(),
    clienteDireccion: input.clienteDireccion.trim() || 'Tacna (por confirmar)',
    clienteTelefono: input.clienteTelefono.trim() || '—',
    tipoMueble: cot.tipoMueble,
    volumenM3,
    montoTotal: cot.resultado.precioVenta,
    montoPagado,
    saldoPendiente,
    estado: 'ANTICIPO_PAGADO',
    fechaCreacion: hoyISO(),
    fechaEntregaEstimada: input.fechaEntregaEstimada || sumarDiasISO(8),
    ordenTrabajo,
    pagos: [pago],
    historial: [
      {
        estado: 'COTIZADO',
        fecha: `${cot.creadoEn} 09:00`,
        responsable: 'Ventas',
      },
      {
        estado: 'ANTICIPO_PAGADO',
        fecha: ahoraTexto(),
        responsable: usuario.nombre,
        nota: `${input.medioPago} S/ ${montoPagado.toFixed(2)} — ${serieNumero}`,
      },
    ],
  }

  cot.convertidaAPedidoId = pedido.id
  state.pedidos.unshift(pedido)

  // RF-007: Descuento automático de planchas del insumo seleccionado (si existe)
  if (input.insumoMelaminaId) {
    const ins = state.insumos.find((i) => i.id === input.insumoMelaminaId)
    if (ins) {
      ins.stockActual = Math.max(0, ins.stockActual - p.cantidadPlanchas)
    }
  }

  guardarEstado(state)
  return { ok: true, pedido }
}

/** RF-002 / RN-KOK-05: Registrar pago de saldo pendiente */
export function registrarPagoSaldo(input: {
  pedidoId: string
  monto: number
  medioPago: MedioPago
  tipoComprobante: TipoComprobante
}): { ok: true; pedido: Pedido } | { ok: false; error: string } {
  const state = cargarEstado()
  const pedido = state.pedidos.find((p) => p.id === input.pedidoId)
  if (!pedido) return { ok: false, error: 'Pedido no encontrado.' }
  if (input.monto <= 0) return { ok: false, error: 'El monto debe ser mayor a 0.' }

  const valDoc = validarDocumentoFiscal(input.tipoComprobante, pedido.clienteDocumento)
  if (!valDoc.valido) return { ok: false, error: valDoc.mensaje! }

  const prefijo = input.tipoComprobante === 'FACTURA' ? 'F001' : 'B001'
  const serieNumero = `${prefijo}-${String(Math.floor(100000 + Math.random() * 899999))}`
  const pago: PagoComprobante = {
    id: `pag-${Date.now()}`,
    pedidoId: pedido.id,
    concepto: input.monto >= pedido.saldoPendiente ? 'SALDO_FINAL' : 'ABONO',
    monto: Number(input.monto),
    medioPago: input.medioPago,
    tipoComprobante: input.tipoComprobante,
    serieNumero,
    documentoCliente: pedido.clienteDocumento,
    estadoSunat: 'VALIDADO_MOCK',
    fecha: hoyISO(),
  }

  pedido.pagos.push(pago)
  pedido.montoPagado = Math.round((pedido.montoPagado + pago.monto) * 100) / 100
  pedido.saldoPendiente = Math.max(
    0,
    Math.round((pedido.montoTotal - pedido.montoPagado) * 100) / 100
  )

  guardarEstado(state)
  return { ok: true, pedido }
}

/** RF-004 + RF-005: Actualizar estado del pedido (validando RN-KOK-05 en entrega) */
export function actualizarEstadoPedido(
  pedidoId: string,
  nuevoEstado: EstadoPedido,
  nota?: string
): { ok: true; pedido: Pedido } | { ok: false; error: string } {
  const state = cargarEstado()
  const pedido = state.pedidos.find((p) => p.id === pedidoId)
  if (!pedido) return { ok: false, error: 'Pedido no encontrado.' }

  if (nuevoEstado === 'ENTREGADO_LIQUIDADO') {
    const val = validarLiquidacionEntrega(pedido)
    if (!val.valido) return { ok: false, error: val.mensaje! }
  }

  const usuario = obtenerUsuarioActivo()
  pedido.estado = nuevoEstado
  pedido.historial.push({
    estado: nuevoEstado,
    fecha: ahoraTexto(),
    responsable: usuario.nombre,
    nota,
  })
  guardarEstado(state)
  return { ok: true, pedido }
}

/** RF-003: Agregar pieza a la Ficha Técnica de Despiece de una OT */
export function agregarPiezaDespiece(
  pedidoId: string,
  pieza: Omit<PiezaDespiece, 'id'>
): Pedido | null {
  const state = cargarEstado()
  const pedido = state.pedidos.find((p) => p.id === pedidoId)
  if (!pedido || !pedido.ordenTrabajo) return null
  pedido.ordenTrabajo.piezas.push({ ...pieza, id: `pz-${Date.now()}` })
  guardarEstado(state)
  return pedido
}

/** RF-003: Eliminar pieza de la Ficha Técnica de Despiece */
export function eliminarPiezaDespiece(
  pedidoId: string,
  piezaId: string
): Pedido | null {
  const state = cargarEstado()
  const pedido = state.pedidos.find((p) => p.id === pedidoId)
  if (!pedido || !pedido.ordenTrabajo) return null
  pedido.ordenTrabajo.piezas = pedido.ordenTrabajo.piezas.filter(
    (pz) => pz.id !== piezaId
  )
  guardarEstado(state)
  return pedido
}

/** RF-007: Ajustar stock de un insumo */
export function ajustarStockInsumo(insumoId: string, delta: number): MaterialInsumo[] {
  const state = cargarEstado()
  const ins = state.insumos.find((i) => i.id === insumoId)
  if (ins) {
    ins.stockActual = Math.max(0, ins.stockActual + delta)
    guardarEstado(state)
  }
  return state.insumos
}

/** RF-007: Crear nuevo insumo */
export function crearInsumoLocal(input: Omit<MaterialInsumo, 'id'>): MaterialInsumo {
  const state = cargarEstado()
  const codigoLimpio = input.codigo.trim().toUpperCase() || `INS-${Date.now().toString().slice(-4)}`
  const nuevo: MaterialInsumo = {
    ...input,
    id: `ins-${Date.now()}`,
    codigo: codigoLimpio,
    descripcion: input.descripcion.trim(),
    unidad: input.unidad.trim().toUpperCase() || 'UNIDAD',
    precioCosto: Math.max(0, Number(input.precioCosto) || 0),
    stockActual: Math.max(0, Number(input.stockActual) || 0),
    stockMinimo: Math.max(0, Number(input.stockMinimo) || 0),
  }
  state.insumos.unshift(nuevo)
  guardarEstado(state)
  return nuevo
}

/** RF-007: Actualizar un insumo existente */
export function actualizarInsumoLocal(
  insumoId: string,
  patch: Partial<Omit<MaterialInsumo, 'id'>>
): MaterialInsumo | null {
  const state = cargarEstado()
  const idx = state.insumos.findIndex((i) => i.id === insumoId)
  if (idx < 0) return null
  const actual = state.insumos[idx]
  const actualizado: MaterialInsumo = {
    ...actual,
    ...patch,
    codigo: (patch.codigo ?? actual.codigo).trim().toUpperCase(),
    descripcion: (patch.descripcion ?? actual.descripcion).trim(),
    unidad: (patch.unidad ?? actual.unidad).trim().toUpperCase(),
    precioCosto: Math.max(0, Number(patch.precioCosto ?? actual.precioCosto) || 0),
    stockActual: Math.max(0, Number(patch.stockActual ?? actual.stockActual) || 0),
    stockMinimo: Math.max(0, Number(patch.stockMinimo ?? actual.stockMinimo) || 0),
  }
  state.insumos[idx] = actualizado
  guardarEstado(state)
  return actualizado
}

/** RF-007: Eliminar un insumo del catálogo */
export function eliminarInsumoLocal(insumoId: string): MaterialInsumo[] {
  const state = cargarEstado()
  state.insumos = state.insumos.filter((i) => i.id !== insumoId)
  guardarEstado(state)
  return state.insumos
}

/** RF-007 + RN-KOK-03: Registrar retazo con clasificación automática */
export function registrarRetazoLocal(input: {
  materialDescripcion: string
  largoM: number
  anchoM: number
  origenOrdenCodigo?: string
}): Retazo {
  const state = cargarEstado()
  const nuevo: Retazo = {
    id: `ret-${Date.now()}`,
    materialDescripcion: input.materialDescripcion.trim(),
    largoM: Number(input.largoM),
    anchoM: Number(input.anchoM),
    clasificacion: clasificarRetazo(Number(input.largoM), Number(input.anchoM)),
    origenOrdenCodigo: input.origenOrdenCodigo?.trim() || undefined,
    registradoEn: hoyISO(),
  }
  state.retazos.unshift(nuevo)
  guardarEstado(state)
  return nuevo
}

/** RF-007: Eliminar retazo del registro */
export function eliminarRetazoLocal(retazoId: string): Retazo[] {
  const state = cargarEstado()
  state.retazos = state.retazos.filter((r) => r.id !== retazoId)
  guardarEstado(state)
  return state.retazos
}
