import { useEffect, useState } from 'react'
import { AlertTriangle, CheckCircle2, MapPin, Truck } from 'lucide-react'
import {
  actualizarEstadoPedido,
  cargarEstado,
  registrarPagoSaldo,
} from '../data/store'
import type { Pedido } from '../domain/types'
import { ETIQUETA_ESTADO } from '../domain/reglasNegocio'
import { tienePermiso } from '../domain/permisos'
import { useUsuarioActivo } from './useUsuarioActivo'
import { BannerRBAC } from './BannerRBAC'

export function DespachoApp() {
  const usuario = useUsuarioActivo()
  const puedeDespachar = tienePermiso(usuario.rol, 'OPERAR_DESPACHO')
  const [pedidos, setPedidos] = useState<Pedido[]>([])
  const [errorMsg, setErrorMsg] = useState<string | null>(null)
  const [okMsg, setOkMsg] = useState<string | null>(null)

  function refrescar() {
    setPedidos(cargarEstado().pedidos)
  }

  useEffect(() => {
    refrescar()
  }, [])

  const enDespacho = pedidos.filter((p) =>
    ['LISTO_DESPACHO', 'EN_RUTA_ENTREGA', 'ENTREGADO_LIQUIDADO'].includes(p.estado)
  )

  const volumenRuta = enDespacho
    .filter((p) => p.estado !== 'ENTREGADO_LIQUIDADO')
    .reduce((acc, p) => acc + p.volumenM3, 0)

  function despachar(p: Pedido) {
    if (!puedeDespachar) return
    setErrorMsg(null)
    setOkMsg(null)
    const res = actualizarEstadoPedido(p.id, 'EN_RUTA_ENTREGA', 'Cargado en unidad de reparto')
    if (!res.ok) setErrorMsg(res.error)
    else setOkMsg(`Pedido ${p.codigo} marcado EN RUTA DE ENTREGA.`)
    refrescar()
  }

  function entregar(p: Pedido) {
    if (!puedeDespachar) return
    setErrorMsg(null)
    setOkMsg(null)
    const res = actualizarEstadoPedido(p.id, 'ENTREGADO_LIQUIDADO', 'Conformidad firmada por cliente')
    if (!res.ok) {
      setErrorMsg(res.error)
      return
    }
    setOkMsg(`Pedido ${p.codigo} ENTREGADO y LIQUIDADO correctamente.`)
    refrescar()
  }

  function cobrarContraEntrega(p: Pedido) {
    if (!puedeDespachar) return
    setErrorMsg(null)
    setOkMsg(null)
    const res = registrarPagoSaldo({
      pedidoId: p.id,
      monto: p.saldoPendiente,
      medioPago: 'YAPE',
      tipoComprobante: p.clienteDocumento.length === 11 ? 'FACTURA' : 'BOLETA',
    })
    if (!res.ok) setErrorMsg(res.error)
    else setOkMsg(`Saldo contra entrega de S/ ${p.saldoPendiente.toFixed(2)} registrado. Ahora puedes confirmar entrega.`)
    refrescar()
  }

  return (
    <div className="space-y-5">
      {!puedeDespachar && <BannerRBAC rol={usuario.rol} accion="OPERAR_DESPACHO" />}
      <div className="grid gap-4 sm:grid-cols-3">
        <div className="rounded-2xl border border-[#E7E3DA] bg-white p-4 shadow-sm">
          <p className="text-xs text-[#7A7A72]">Pedidos listos / en ruta</p>
          <p className="mt-1 text-2xl font-bold text-[#293A32]">
            {enDespacho.filter((p) => p.estado !== 'ENTREGADO_LIQUIDADO').length}
          </p>
        </div>
        <div className="rounded-2xl border border-[#E7E3DA] bg-white p-4 shadow-sm">
          <p className="text-xs text-[#7A7A72]">Volumen consolidado pendiente</p>
          <p className="mt-1 text-2xl font-bold text-[#A37754]">
            {volumenRuta.toFixed(2)} m³
          </p>
        </div>
        <div className="rounded-2xl border border-[#E7E3DA] bg-white p-4 shadow-sm">
          <p className="text-xs text-[#7A7A72]">Entregados y liquidados</p>
          <p className="mt-1 text-2xl font-bold text-[#4F8A5B]">
            {enDespacho.filter((p) => p.estado === 'ENTREGADO_LIQUIDADO').length}
          </p>
        </div>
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

      <section className="rounded-2xl border border-[#E7E3DA] bg-white p-5 shadow-sm">
        <div className="mb-4 flex items-center gap-2 border-b border-[#E7E3DA] pb-3">
          <Truck className="size-5 text-[#A37754]" />
          <h2 className="font-semibold text-[#293A32]">Hoja de Ruta y Guías de Despacho</h2>
        </div>

        {enDespacho.length === 0 ? (
          <p className="py-6 text-center text-sm text-[#7A7A72]">
            Aún no hay pedidos en estado <strong>Listo para Despacho</strong>. Avanza un pedido desde{' '}
            <a href="/taller" className="font-medium text-[#293A32] underline">
              Taller
            </a>
            .
          </p>
        ) : (
          <div className="space-y-3">
            {enDespacho.map((p) => (
              <div
                key={p.id}
                className="flex flex-wrap items-center justify-between gap-4 rounded-xl border border-[#E7E3DA] bg-[#FBF9F5] p-4 text-xs"
              >
                <div className="space-y-1">
                  <div className="flex items-center gap-2">
                    <strong className="text-sm text-[#293A32]">{p.codigo}</strong>
                    <span className="rounded-full bg-white px-2 py-0.5 text-[11px] font-medium">
                      {ETIQUETA_ESTADO[p.estado]}
                    </span>
                    <span className="text-[#A37754]">{p.volumenM3} m³</span>
                  </div>
                  <p className="text-[#292A27]">
                    {p.clienteNombre} · Tel: {p.clienteTelefono} · {p.tipoMueble}
                  </p>
                  <p className="inline-flex items-center gap-1 text-[#7A7A72]">
                    <MapPin className="size-3.5" /> {p.clienteDireccion}
                  </p>
                </div>

                <div className="flex flex-wrap items-center gap-2">
                  {p.saldoPendiente > 0 && p.estado !== 'ENTREGADO_LIQUIDADO' && (
                    <button
                      type="button"
                      disabled={!puedeDespachar}
                      onClick={() => cobrarContraEntrega(p)}
                      className="rounded-lg border border-amber-300 bg-amber-50 px-3 py-1.5 font-medium text-amber-800 hover:bg-amber-100 disabled:cursor-not-allowed disabled:opacity-45"
                    >
                      Cobrar saldo S/ {p.saldoPendiente.toFixed(2)}
                    </button>
                  )}
                  {p.estado === 'LISTO_DESPACHO' && (
                    <button
                      type="button"
                      disabled={!puedeDespachar}
                      onClick={() => despachar(p)}
                      className="rounded-lg bg-[#293A32] px-3 py-1.5 font-medium text-white hover:bg-[#1f2c26] disabled:cursor-not-allowed disabled:opacity-45"
                    >
                      Salir a ruta
                    </button>
                  )}
                  {p.estado === 'EN_RUTA_ENTREGA' && (
                    <button
                      type="button"
                      disabled={!puedeDespachar}
                      onClick={() => entregar(p)}
                      className="rounded-lg bg-[#4F8A5B] px-3 py-1.5 font-medium text-white hover:bg-[#3f724a] disabled:cursor-not-allowed disabled:opacity-45"
                    >
                      Confirmar entrega (RN-KOK-05)
                    </button>
                  )}
                </div>
              </div>
            ))}
          </div>
        )}
      </section>
    </div>
  )
}
