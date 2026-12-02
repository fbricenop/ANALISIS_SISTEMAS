/**
 * Motor de Reglas de Negocio (RN-KOK-01 .. RN-KOK-05)
 * Fuente: ESQUEMA_MAESTRO_KOKI.md — Sección 4
 */

import type {
  ClasificacionRetazo,
  EstadoPedido,
  ParametrosCotizacionInput,
  Pedido,
  ResultadoCotizacion,
  TipoComprobante,
} from './types'

const redondear2 = (n: number) => Math.round((n + Number.EPSILON) * 100) / 100

/**
 * RN-KOK-01 (Cálculo de Cotización Paramétrica):
 * PrecioVenta = (Planchas * CostoPlancha * (1 + %Merma) + CostoHerrajes + CostoAdicionales + ManoObra) * (1 + %MargenGanancia)
 */
export function calcularCotizacionParametrica(
  input: ParametrosCotizacionInput
): ResultadoCotizacion {
  const factorMerma = 1 + Math.max(0, input.porcMerma) / 100
  const factorMargen = 1 + Math.max(0, input.porcMargenGanancia) / 100

  const costoPlanchasConMerma = redondear2(
    Math.max(0, input.cantidadPlanchas) * Math.max(0, input.costoPlancha) * factorMerma
  )
  const costoTotalProduccion = redondear2(
    costoPlanchasConMerma +
      Math.max(0, input.costoHerrajes) +
      Math.max(0, input.costoAdicionales) +
      Math.max(0, input.costoManoObra)
  )
  const precioVenta = redondear2(costoTotalProduccion * factorMargen)
  const margenGananciaMonto = redondear2(precioVenta - costoTotalProduccion)
  const anticipoMinimo50 = redondear2(precioVenta * 0.5)

  return {
    costoPlanchasConMerma,
    costoTotalProduccion,
    margenGananciaMonto,
    precioVenta,
    anticipoMinimo50,
  }
}

/**
 * RN-KOK-02 (Anticipo Obligatorio de Inicio de Fabricación):
 * Ningún pedido entra a producción sin un anticipo >= 50% del total cotizado.
 */
export function validarAnticipoObligatorio(
  montoTotal: number,
  montoAnticipo: number
): { valido: boolean; minimoRequerido: number; mensaje?: string } {
  const minimoRequerido = redondear2(montoTotal * 0.5)
  if (montoAnticipo < minimoRequerido) {
    return {
      valido: false,
      minimoRequerido,
      mensaje: `RN-KOK-02: El anticipo (S/ ${montoAnticipo.toFixed(2)}) debe ser al menos el 50% del total (S/ ${minimoRequerido.toFixed(2)}).`,
    }
  }
  return { valido: true, minimoRequerido }
}

/**
 * RN-KOK-03 (Tolerancia de Retazos e Insumos):
 * Remanente > 0.50 m x 0.50 m => RETAZO_REAPROVECHABLE; menor o igual => MERMA_DESECHO.
 */
export function clasificarRetazo(largoM: number, anchoM: number): ClasificacionRetazo {
  return largoM > 0.5 && anchoM > 0.5 ? 'RETAZO_REAPROVECHABLE' : 'MERMA_DESECHO'
}

/**
 * RN-KOK-04 (Validación Fiscal SUNAT):
 * Boleta requiere DNI (8 dígitos) o RUC (11); Factura requiere obligatoriamente RUC (11 dígitos).
 */
export function validarDocumentoFiscal(
  tipoComprobante: TipoComprobante,
  documento: string
): { valido: boolean; mensaje?: string } {
  const limpio = documento.trim()
  if (tipoComprobante === 'FACTURA') {
    if (!/^\d{11}$/.test(limpio)) {
      return {
        valido: false,
        mensaje: 'RN-KOK-04: Una Factura electrónica requiere un RUC válido de 11 dígitos.',
      }
    }
    return { valido: true }
  }
  if (!/^\d{8}$/.test(limpio) && !/^\d{11}$/.test(limpio)) {
    return {
      valido: false,
      mensaje: 'RN-KOK-04: Una Boleta electrónica requiere un DNI (8 dígitos) o RUC (11 dígitos).',
    }
  }
  return { valido: true }
}

/**
 * RN-KOK-05 (Liquidación Contra Entrega):
 * No se puede liberar la Guía de Despacho a ENTREGADO_LIQUIDADO si existe saldo pendiente > 0.
 */
export function validarLiquidacionEntrega(
  pedido: Pick<Pedido, 'saldoPendiente'>
): { valido: boolean; mensaje?: string } {
  if (pedido.saldoPendiente > 0.01) {
    return {
      valido: false,
      mensaje: `RN-KOK-05: No se puede marcar como ENTREGADO. Falta liquidar un saldo de S/ ${pedido.saldoPendiente.toFixed(2)}.`,
    }
  }
  return { valido: true }
}

/** Flujo oficial ME-01 (Ciclo de Vida del Pedido) */
export const FLUJO_ESTADOS_PEDIDO: EstadoPedido[] = [
  'COTIZADO',
  'ANTICIPO_PAGADO',
  'EN_DISENO_DESPIECE',
  'EN_CORTE',
  'EN_TALLER_ARMADO',
  'LISTO_DESPACHO',
  'EN_RUTA_ENTREGA',
  'ENTREGADO_LIQUIDADO',
]

export const ETIQUETA_ESTADO: Record<EstadoPedido, string> = {
  COTIZADO: 'Cotizado',
  ANTICIPO_PAGADO: 'Anticipo Pagado (50%)',
  EN_DISENO_DESPIECE: 'En Diseño y Despiece',
  EN_CORTE: 'En Corte Externo',
  EN_TALLER_ARMADO: 'En Armado (Taller)',
  LISTO_DESPACHO: 'Listo para Despacho',
  EN_RUTA_ENTREGA: 'En Ruta de Entrega',
  ENTREGADO_LIQUIDADO: 'Entregado y Liquidado',
  CANCELADO: 'Cancelado',
}

export function porcentajeAvancePedido(estado: EstadoPedido): number {
  if (estado === 'CANCELADO') return 0
  const idx = FLUJO_ESTADOS_PEDIDO.indexOf(estado)
  if (idx < 0) return 0
  return Math.round((idx / (FLUJO_ESTADOS_PEDIDO.length - 1)) * 100)
}
