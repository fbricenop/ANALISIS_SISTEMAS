/**
 * Datos semilla realistas para Mueblería Koki (Tacna, Perú)
 * Permiten demostrar todos los RF (RF-001..RF-008) desde el primer arranque.
 */

import type {
  Cotizacion,
  MaterialInsumo,
  Pedido,
  Retazo,
  Usuario,
} from '../domain/types'
import { calcularCotizacionParametrica } from '../domain/reglasNegocio'

export const USUARIOS_DEMO: Usuario[] = [
  { id: 'u-admin', nombre: 'Koki (Dueño / Admin)', rol: 'ADMIN', email: 'admin@kokimuebles.pe' },
  { id: 'u-vend', nombre: 'Lucía (Ventas y Caja)', rol: 'VENDEDOR_CAJA', email: 'ventas@kokimuebles.pe' },
  { id: 'u-carp', nombre: 'Maestro Carlos (Taller)', rol: 'CARPINTERO', email: 'taller@kokimuebles.pe' },
  { id: 'u-trans', nombre: 'Miguel (Transportista)', rol: 'TRANSPORTISTA', email: 'despacho@kokimuebles.pe' },
]

export const INSUMOS_INICIALES: MaterialInsumo[] = [
  {
    id: 'ins-1',
    codigo: 'MEL-BLA-18',
    descripcion: 'Plancha Melamina Blanco Pelíkano 18mm (2.14x2.44m)',
    categoria: 'MELAMINA',
    unidad: 'PLANCHA',
    precioCosto: 165,
    stockActual: 14,
    stockMinimo: 6,
  },
  {
    id: 'ins-2',
    codigo: 'MEL-ROB-18',
    descripcion: 'Plancha Melamina Roble Santana 18mm (2.14x2.44m)',
    categoria: 'MELAMINA',
    unidad: 'PLANCHA',
    precioCosto: 195,
    stockActual: 4,
    stockMinimo: 5, // Alerta de stock mínimo activa (RF-007)
  },
  {
    id: 'ins-3',
    codigo: 'HER-BIS-SC',
    descripcion: 'Bisagra cazoleta cierre suave (par)',
    categoria: 'HERRAJES',
    unidad: 'PAR',
    precioCosto: 12,
    stockActual: 28,
    stockMinimo: 15,
  },
  {
    id: 'ins-4',
    codigo: 'HER-COR-45',
    descripcion: 'Corredera telescópica 45cm pesada (par)',
    categoria: 'HERRAJES',
    unidad: 'PAR',
    precioCosto: 24,
    stockActual: 5,
    stockMinimo: 10, // Alerta de stock mínimo activa (RF-007)
  },
  {
    id: 'ins-5',
    codigo: 'ILU-LED-3K',
    descripcion: 'Tira LED cálida 3000K + perfil aluminio (metro)',
    categoria: 'ILUMINACION',
    unidad: 'METRO',
    precioCosto: 18,
    stockActual: 12,
    stockMinimo: 8,
  },
]

export const RETAZOS_INICIALES: Retazo[] = [
  {
    id: 'ret-1',
    materialDescripcion: 'Melamina Roble Santana 18mm',
    largoM: 1.2,
    anchoM: 0.65,
    clasificacion: 'RETAZO_REAPROVECHABLE',
    origenOrdenCodigo: 'OT-2026-0001',
    registradoEn: '2026-12-01',
  },
  {
    id: 'ret-2',
    materialDescripcion: 'Melamina Blanco 18mm',
    largoM: 0.4,
    anchoM: 0.35,
    clasificacion: 'MERMA_DESECHO',
    origenOrdenCodigo: 'OT-2026-0001',
    registradoEn: '2026-12-01',
  },
]

const paramsDemo = {
  altoCm: 210,
  anchoCm: 180,
  fondoCm: 55,
  cantidadPlanchas: 4,
  costoPlancha: 195,
  porcMerma: 10,
  costoHerrajes: 180,
  costoAdicionales: 90,
  costoManoObra: 380,
  porcMargenGanancia: 30,
}

export const COTIZACIONES_INICIALES: Cotizacion[] = [
  {
    id: 'cot-1',
    codigo: 'COT-2026-0001',
    clienteId: 'cli-1',
    clienteNombre: 'María Elena Quispe',
    clienteDocumento: '45821903',
    tipoMueble: 'Ropero 4 puertas + cajonera',
    colorMelamina: 'Roble Santana 18mm',
    parametros: paramsDemo,
    resultado: calcularCotizacionParametrica(paramsDemo),
    creadoEn: '2026-11-28',
    validaHasta: '2026-12-13',
    convertidaAPedidoId: 'ped-1',
  },
]

const totalPed1 = calcularCotizacionParametrica(paramsDemo).precioVenta
const anticipoPed1 = Math.round(totalPed1 * 0.5 * 100) / 100

export const PEDIDOS_INICIALES: Pedido[] = [
  {
    id: 'ped-1',
    codigo: 'PED-2026-0001',
    codigoSeguimiento: 'KOKI-2026',
    cotizacionId: 'cot-1',
    clienteId: 'cli-1',
    clienteNombre: 'María Elena Quispe',
    clienteDocumento: '45821903',
    clienteDireccion: 'Av. Bolognesi 842, Cercado, Tacna',
    clienteTelefono: '952418302',
    tipoMueble: 'Ropero 4 puertas + cajonera',
    volumenM3: 2.08,
    montoTotal: totalPed1,
    montoPagado: anticipoPed1,
    saldoPendiente: Math.round((totalPed1 - anticipoPed1) * 100) / 100,
    estado: 'EN_TALLER_ARMADO',
    fechaCreacion: '2026-11-28',
    fechaEntregaEstimada: '2026-12-06',
    ordenTrabajo: {
      id: 'ot-1',
      codigo: 'OT-2026-0001',
      pedidoId: 'ped-1',
      responsableCarpintero: 'Maestro Carlos',
      notasTecnicas: 'Canto grueso 2mm en puertas. Tira LED cálida en barra superior.',
      creadaEn: '2026-11-28',
      piezas: [
        { id: 'pz-1', nombre: 'Lateral exterior', cantidad: 2, largoCm: 210, anchoCm: 55, canto: '1 largo' },
        { id: 'pz-2', nombre: 'Puerta principal', cantidad: 4, largoCm: 198, anchoCm: 44.5, canto: '4 lados (2mm)' },
        { id: 'pz-3', nombre: 'Repisa interna', cantidad: 5, largoCm: 86, anchoCm: 50, canto: '1 largo' },
        { id: 'pz-4', nombre: 'Frente de cajón', cantidad: 3, largoCm: 85, anchoCm: 20, canto: '4 lados' },
      ],
    },
    pagos: [
      {
        id: 'pag-1',
        pedidoId: 'ped-1',
        concepto: 'ANTICIPO',
        monto: anticipoPed1,
        medioPago: 'YAPE',
        tipoComprobante: 'BOLETA',
        serieNumero: 'B001-000142',
        documentoCliente: '45821903',
        estadoSunat: 'VALIDADO_MOCK',
        fecha: '2026-11-28',
      },
    ],
    historial: [
      { estado: 'COTIZADO', fecha: '2026-11-28 09:30', responsable: 'Lucía (Ventas)' },
      { estado: 'ANTICIPO_PAGADO', fecha: '2026-11-28 10:15', responsable: 'Lucía (Caja)', nota: 'Yape 50% — Boleta B001-000142' },
      { estado: 'EN_DISENO_DESPIECE', fecha: '2026-11-28 14:00', responsable: 'Lucía (Ventas)' },
      { estado: 'EN_CORTE', fecha: '2026-11-29 08:45', responsable: 'Maestro Carlos', nota: 'Enviado a empresa cortadora' },
      { estado: 'EN_TALLER_ARMADO', fecha: '2026-12-01 11:00', responsable: 'Maestro Carlos' },
    ],
  },
]
