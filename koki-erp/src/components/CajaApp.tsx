import { useEffect, useState } from 'react'
import { AlertTriangle, CheckCircle2, Receipt, Wallet } from 'lucide-react'
import {
  cargarEstado,
  registrarAnticipoYCrearPedido,
  registrarPagoSaldo,
} from '../data/store'
import type {
  Cotizacion,
  MaterialInsumo,
  MedioPago,
  Pedido,
  TipoComprobante,
} from '../domain/types'
import { ETIQUETA_ESTADO } from '../domain/reglasNegocio'
import { tienePermiso } from '../domain/permisos'
import { useUsuarioActivo } from './useUsuarioActivo'
import { BannerRBAC } from './BannerRBAC'

export function CajaApp() {
  const usuario = useUsuarioActivo()
  const puedeCobrar = tienePermiso(usuario.rol, 'COBRAR_CAJA')
  const [cotizaciones, setCotizaciones] = useState<Cotizacion[]>([])
  const [pedidos, setPedidos] = useState<Pedido[]>([])
  const [melaminas, setMelaminas] = useState<MaterialInsumo[]>([])

  const [cotId, setCotId] = useState('')
  const [montoAnticipo, setMontoAnticipo] = useState('')
  const [medioPago, setMedioPago] = useState<MedioPago>('YAPE')
  const [tipoComprobante, setTipoComprobante] = useState<TipoComprobante>('BOLETA')
  const [documento, setDocumento] = useState('')
  const [direccion, setDireccion] = useState('')
  const [telefono, setTelefono] = useState('')
  const [fechaEntrega, setFechaEntrega] = useState('')
  const [insumoId, setInsumoId] = useState('')

  const [errorMsg, setErrorMsg] = useState<string | null>(null)
  const [okMsg, setOkMsg] = useState<string | null>(null)

  function refrescar() {
    const st = cargarEstado()
    const pendientes = st.cotizaciones.filter((c) => !c.convertidaAPedidoId)
    setCotizaciones(pendientes)
    setPedidos(st.pedidos)
    const mels = st.insumos.filter((i) => i.categoria === 'MELAMINA')
    setMelaminas(mels)
    if (pendientes.length > 0 && !cotId) {
      seleccionarCotizacion(pendientes[0], mels[0]?.id ?? '')
    }
  }

  function seleccionarCotizacion(c: Cotizacion, defaultInsumoId?: string) {
    setCotId(c.id)
    setMontoAnticipo(String(c.resultado.anticipoMinimo50))
    setDocumento(c.clienteDocumento)
    if (defaultInsumoId) setInsumoId(defaultInsumoId)
    setErrorMsg(null)
    setOkMsg(null)
  }

  useEffect(() => {
    refrescar()
  }, [])

  const cotSeleccionada = cotizaciones.find((c) => c.id === cotId)

  function handleCobrarAnticipo(e: React.FormEvent) {
    e.preventDefault()
    if (!puedeCobrar) return
    setErrorMsg(null)
    setOkMsg(null)
    if (!cotSeleccionada) return

    const res = registrarAnticipoYCrearPedido({
      cotizacionId: cotSeleccionada.id,
      montoAnticipo: Number(montoAnticipo),
      medioPago,
      tipoComprobante,
      documentoCliente: documento,
      clienteDireccion: direccion,
      clienteTelefono: telefono,
      fechaEntregaEstimada: fechaEntrega,
      insumoMelaminaId: insumoId || undefined,
    })

    if (!res.ok) {
      setErrorMsg(res.error)
      return
    }
    setOkMsg(
      `Pedido ${res.pedido.codigo} creado, Orden de Trabajo ${res.pedido.ordenTrabajo?.codigo} habilitada y código de rastreo ${res.pedido.codigoSeguimiento} generado.`
    )
    setCotId('')
    setDireccion('')
    setTelefono('')
    refrescar()
  }

  function handleLiquidarSaldo(pedido: Pedido) {
    if (!puedeCobrar) return
    setErrorMsg(null)
    setOkMsg(null)
    const res = registrarPagoSaldo({
      pedidoId: pedido.id,
      monto: pedido.saldoPendiente,
      medioPago: 'YAPE',
      tipoComprobante: pedido.clienteDocumento.length === 11 ? 'FACTURA' : 'BOLETA',
    })
    if (!res.ok) {
      setErrorMsg(res.error)
      return
    }
    setOkMsg(`Saldo del pedido ${pedido.codigo} liquidado al 100%. Ya puede entregarse (RN-KOK-05).`)
    refrescar()
  }

  return (
    <div>
      {!puedeCobrar && <BannerRBAC rol={usuario.rol} accion="COBRAR_CAJA" />}
      <div className="grid gap-6 lg:grid-cols-2">
      <section className="rounded-2xl border border-[#E7E3DA] bg-white p-5 shadow-sm">
        <div className="mb-4 flex items-center justify-between border-b border-[#E7E3DA] pb-3">
          <div className="flex items-center gap-2">
            <Wallet className="size-5 text-[#4F8A5B]" />
            <h2 className="font-semibold text-[#293A32]">
              Registrar Anticipo y Emitir Comprobante
            </h2>
          </div>
          <span className="rounded-full bg-[#EEF5F0] px-2.5 py-0.5 text-[11px] font-medium text-[#4F8A5B]">
            RN-KOK-02 · RN-KOK-04
          </span>
        </div>

        {cotizaciones.length === 0 ? (
          <div className="rounded-xl bg-[#FBF9F5] p-6 text-center text-sm text-[#7A7A72]">
            No hay cotizaciones pendientes de anticipo.{' '}
            <a href="/cotizador" className="font-medium text-[#293A32] underline">
              Crear una en el Cotizador
            </a>
            .
          </div>
        ) : (
          <form onSubmit={handleCobrarAnticipo} className="space-y-4">
            <label className="block text-xs font-medium">
              Seleccionar cotización pendiente
              <select
                value={cotId}
                onChange={(e) => {
                  const found = cotizaciones.find((c) => c.id === e.target.value)
                  if (found) seleccionarCotizacion(found)
                }}
                className="mt-1 w-full rounded-xl border border-[#E7E3DA] bg-white px-3 py-2 text-sm"
              >
                {cotizaciones.map((c) => (
                  <option key={c.id} value={c.id}>
                    {c.codigo} — {c.clienteNombre} (S/ {c.resultado.precioVenta.toFixed(2)})
                  </option>
                ))}
              </select>
            </label>

            {cotSeleccionada && (
              <div className="rounded-xl bg-[#FBF9F5] p-3 text-xs">
                <p className="font-semibold text-[#293A32]">
                  {cotSeleccionada.tipoMueble} · {cotSeleccionada.colorMelamina}
                </p>
                <p className="mt-1 text-[#7A7A72]">
                  Total: <strong>S/ {cotSeleccionada.resultado.precioVenta.toFixed(2)}</strong> ·
                  Mínimo 50% obligatorio:{' '}
                  <strong className="text-[#4F8A5B]">
                    S/ {cotSeleccionada.resultado.anticipoMinimo50.toFixed(2)}
                  </strong>
                </p>
              </div>
            )}

            <div className="grid gap-3 sm:grid-cols-2">
              <label className="text-xs font-medium">
                Monto anticipo (S/)
                <input
                  type="number"
                  step="0.01"
                  required
                  value={montoAnticipo}
                  onChange={(e) => setMontoAnticipo(e.target.value)}
                  className="mt-1 w-full rounded-xl border border-[#E7E3DA] px-3 py-2 text-sm"
                />
              </label>
              <label className="text-xs font-medium">
                Medio de pago
                <select
                  value={medioPago}
                  onChange={(e) => setMedioPago(e.target.value as MedioPago)}
                  className="mt-1 w-full rounded-xl border border-[#E7E3DA] bg-white px-3 py-2 text-sm"
                >
                  <option value="YAPE">Yape</option>
                  <option value="PLIN">Plin</option>
                  <option value="EFECTIVO">Efectivo</option>
                  <option value="TRANSFERENCIA">Transferencia</option>
                  <option value="TARJETA">Tarjeta POS</option>
                </select>
              </label>
              <label className="text-xs font-medium">
                Comprobante SUNAT
                <select
                  value={tipoComprobante}
                  onChange={(e) => setTipoComprobante(e.target.value as TipoComprobante)}
                  className="mt-1 w-full rounded-xl border border-[#E7E3DA] bg-white px-3 py-2 text-sm"
                >
                  <option value="BOLETA">Boleta Electrónica</option>
                  <option value="FACTURA">Factura Electrónica</option>
                </select>
              </label>
              <label className="text-xs font-medium">
                DNI (8) / RUC (11)
                <input
                  type="text"
                  required
                  value={documento}
                  onChange={(e) => setDocumento(e.target.value)}
                  className="mt-1 w-full rounded-xl border border-[#E7E3DA] px-3 py-2 text-sm"
                />
              </label>
              <label className="text-xs font-medium">
                Dirección de entrega (Tacna)
                <input
                  type="text"
                  value={direccion}
                  onChange={(e) => setDireccion(e.target.value)}
                  placeholder="Av. Leguía 1240, Tacna"
                  className="mt-1 w-full rounded-xl border border-[#E7E3DA] px-3 py-2 text-sm"
                />
              </label>
              <label className="text-xs font-medium">
                Teléfono cliente
                <input
                  type="text"
                  value={telefono}
                  onChange={(e) => setTelefono(e.target.value)}
                  placeholder="952000000"
                  className="mt-1 w-full rounded-xl border border-[#E7E3DA] px-3 py-2 text-sm"
                />
              </label>
              <label className="text-xs font-medium">
                Fecha entrega estimada
                <input
                  type="date"
                  value={fechaEntrega}
                  onChange={(e) => setFechaEntrega(e.target.value)}
                  className="mt-1 w-full rounded-xl border border-[#E7E3DA] px-3 py-2 text-sm"
                />
              </label>
              <label className="text-xs font-medium">
                Descontar planchas de (RF-007)
                <select
                  value={insumoId}
                  onChange={(e) => setInsumoId(e.target.value)}
                  className="mt-1 w-full rounded-xl border border-[#E7E3DA] bg-white px-3 py-2 text-sm"
                >
                  <option value="">No descontar aún</option>
                  {melaminas.map((m) => (
                    <option key={m.id} value={m.id}>
                      {m.codigo} (stock: {m.stockActual})
                    </option>
                  ))}
                </select>
              </label>
            </div>

            {errorMsg && (
              <div className="flex items-start gap-2 rounded-xl bg-red-50 p-3 text-xs font-medium text-red-700">
                <AlertTriangle className="mt-0.5 size-4 shrink-0" />
                <span>{errorMsg}</span>
              </div>
            )}

            {okMsg && (
              <div className="flex items-start gap-2 rounded-xl bg-[#EEF5F0] p-3 text-xs font-medium text-[#293A32]">
                <CheckCircle2 className="mt-0.5 size-4 shrink-0 text-[#4F8A5B]" />
                <span>{okMsg}</span>
              </div>
            )}

            <button
              type="submit"
              disabled={!puedeCobrar}
              className="w-full rounded-xl bg-[#4F8A5B] px-4 py-2.5 text-sm font-medium text-white hover:bg-[#3f724a] disabled:cursor-not-allowed disabled:opacity-45"
            >
              {puedeCobrar
                ? 'Validar anticipo, emitir comprobante y generar OT'
                : 'Sin permiso de Caja (RBAC)'}
            </button>
          </form>
        )}
      </section>

      <section className="rounded-2xl border border-[#E7E3DA] bg-white p-5 shadow-sm">
        <div className="mb-4 flex items-center gap-2 border-b border-[#E7E3DA] pb-3">
          <Receipt className="size-5 text-[#A37754]" />
          <h2 className="font-semibold text-[#293A32]">
            Pedidos y Cuentas por Cobrar ({pedidos.length})
          </h2>
        </div>

        <div className="space-y-3">
          {pedidos.map((p) => (
            <div
              key={p.id}
              className="rounded-xl border border-[#E7E3DA] bg-[#FBF9F5] p-3.5 text-xs"
            >
              <div className="flex flex-wrap items-center justify-between gap-2">
                <span className="font-semibold text-[#293A32]">
                  {p.codigo} · <code className="text-[#A37754]">{p.codigoSeguimiento}</code>
                </span>
                <span className="rounded-full bg-white px-2 py-0.5 text-[11px] font-medium text-[#293A32]">
                  {ETIQUETA_ESTADO[p.estado]}
                </span>
              </div>
              <p className="mt-1 text-[#292A27]">
                {p.clienteNombre} — {p.tipoMueble}
              </p>
              <div className="mt-2 grid grid-cols-3 gap-2 rounded-lg bg-white p-2 text-center">
                <div>
                  <span className="block text-[10px] text-[#7A7A72]">Total</span>
                  <strong>S/ {p.montoTotal.toFixed(2)}</strong>
                </div>
                <div>
                  <span className="block text-[10px] text-[#7A7A72]">Pagado</span>
                  <strong className="text-[#4F8A5B]">S/ {p.montoPagado.toFixed(2)}</strong>
                </div>
                <div>
                  <span className="block text-[10px] text-[#7A7A72]">Saldo</span>
                  <strong className={p.saldoPendiente > 0 ? 'text-amber-700' : 'text-[#4F8A5B]'}>
                    S/ {p.saldoPendiente.toFixed(2)}
                  </strong>
                </div>
              </div>

              <div className="mt-2 flex flex-wrap items-center justify-between gap-2">
                <span className="text-[11px] text-[#7A7A72]">
                  Comprobantes: {p.pagos.map((x) => `${x.serieNumero} (${x.medioPago})`).join(', ')}
                </span>
                {p.saldoPendiente > 0 && (
                  <button
                    type="button"
                    disabled={!puedeCobrar}
                    onClick={() => handleLiquidarSaldo(p)}
                    className="rounded-lg bg-[#293A32] px-2.5 py-1 text-[11px] font-medium text-white hover:bg-[#1f2c26] disabled:cursor-not-allowed disabled:opacity-45"
                  >
                    Liquidar saldo (S/ {p.saldoPendiente.toFixed(2)})
                  </button>
                )}
              </div>
            </div>
          ))}
        </div>
      </section>
    </div>
    </div>
  )
}
