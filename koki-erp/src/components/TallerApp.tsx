import { useEffect, useState } from 'react'
import { ArrowRight, Hammer, Plus, Printer, Trash2 } from 'lucide-react'
import {
  actualizarEstadoPedido,
  agregarPiezaDespiece,
  cargarEstado,
  eliminarPiezaDespiece,
} from '../data/store'
import { tienePermiso } from '../domain/permisos'
import type { EstadoPedido, Pedido } from '../domain/types'
import { useUsuarioActivo } from './useUsuarioActivo'
import { BannerRBAC } from './BannerRBAC'

const COLUMNAS_TALLER: { estado: EstadoPedido; titulo: string; siguiente?: EstadoPedido }[] = [
  { estado: 'ANTICIPO_PAGADO', titulo: 'Anticipo Pagado', siguiente: 'EN_DISENO_DESPIECE' },
  { estado: 'EN_DISENO_DESPIECE', titulo: 'Diseño y Despiece', siguiente: 'EN_CORTE' },
  { estado: 'EN_CORTE', titulo: 'En Corte Externo', siguiente: 'EN_TALLER_ARMADO' },
  { estado: 'EN_TALLER_ARMADO', titulo: 'En Armado (Taller)', siguiente: 'LISTO_DESPACHO' },
  { estado: 'LISTO_DESPACHO', titulo: 'Listo para Despacho' },
]

export function TallerApp() {
  const usuario = useUsuarioActivo()
  const puedeOperar = tienePermiso(usuario.rol, 'OPERAR_TALLER')
  const [pedidos, setPedidos] = useState<Pedido[]>([])
  const [pedidoActivoId, setPedidoActivoId] = useState<string | null>(null)
  const [piezaNombre, setPiezaNombre] = useState('')
  const [piezaCant, setPiezaCant] = useState(1)
  const [piezaLargo, setPiezaLargo] = useState(80)
  const [piezaAncho, setPiezaAncho] = useState(40)
  const [piezaCanto, setPiezaCanto] = useState('1 largo')

  function refrescar() {
    const st = cargarEstado()
    setPedidos(st.pedidos)
    if (!pedidoActivoId && st.pedidos.length > 0) {
      setPedidoActivoId(st.pedidos[0].id)
    }
  }

  useEffect(() => {
    refrescar()
  }, [])

  function avanzar(pedidoId: string, siguiente: EstadoPedido) {
    if (!puedeOperar) return
    actualizarEstadoPedido(pedidoId, siguiente)
    refrescar()
  }

  function handleAgregarPieza(e: React.FormEvent) {
    e.preventDefault()
    if (!puedeOperar || !pedidoActivoId || !piezaNombre.trim()) return
    agregarPiezaDespiece(pedidoActivoId, {
      nombre: piezaNombre.trim(),
      cantidad: Number(piezaCant),
      largoCm: Number(piezaLargo),
      anchoCm: Number(piezaAncho),
      canto: piezaCanto.trim() || '1 largo',
    })
    setPiezaNombre('')
    refrescar()
  }

  function handleEliminarPieza(piezaId: string) {
    if (!puedeOperar || !pedidoActivoId) return
    eliminarPiezaDespiece(pedidoActivoId, piezaId)
    refrescar()
  }

  const pedidoActivo = pedidos.find((p) => p.id === pedidoActivoId)

  return (
    <div className="space-y-6">
      {!puedeOperar && <BannerRBAC rol={usuario.rol} accion="OPERAR_TALLER" />}
      <section className="grid gap-3 md:grid-cols-5">
        {COLUMNAS_TALLER.map((col) => {
          const items = pedidos.filter((p) => p.estado === col.estado)
          return (
            <div
              key={col.estado}
              className="rounded-2xl border border-[#E7E3DA] bg-white p-3 shadow-sm"
            >
              <div className="mb-3 flex items-center justify-between border-b border-[#E7E3DA] pb-2">
                <h2 className="text-xs font-semibold text-[#293A32]">{col.titulo}</h2>
                <span className="rounded-full bg-[#F3EEE6] px-2 py-0.5 text-[10px] font-bold text-[#A37754]">
                  {items.length}
                </span>
              </div>
              <div className="space-y-2.5">
                {items.length === 0 && (
                  <p className="py-4 text-center text-[11px] text-[#7A7A72]">Sin pedidos</p>
                )}
                {items.map((p) => (
                  <div
                    key={p.id}
                    onClick={() => setPedidoActivoId(p.id)}
                    className={`cursor-pointer rounded-xl border p-2.5 text-xs transition ${
                      pedidoActivoId === p.id
                        ? 'border-[#293A32] bg-[#FBF9F5]'
                        : 'border-[#E7E3DA] bg-white hover:border-[#A37754]'
                    }`}
                  >
                    <p className="font-semibold text-[#293A32]">{p.ordenTrabajo?.codigo ?? p.codigo}</p>
                    <p className="mt-0.5 text-[11px] text-[#292A27]">{p.tipoMueble}</p>
                    <p className="text-[10px] text-[#7A7A72]">{p.clienteNombre}</p>
                    {col.siguiente && (
                      <button
                        type="button"
                        disabled={!puedeOperar}
                        onClick={(e) => {
                          e.stopPropagation()
                          avanzar(p.id, col.siguiente!)
                        }}
                        className="mt-2 inline-flex w-full items-center justify-center gap-1 rounded-lg bg-[#293A32] px-2 py-1 text-[11px] font-medium text-white hover:bg-[#1f2c26] disabled:cursor-not-allowed disabled:opacity-45"
                      >
                        Avanzar <ArrowRight className="size-3" />
                      </button>
                    )}
                  </div>
                ))}
              </div>
            </div>
          )
        })}
      </section>

      {pedidoActivo?.ordenTrabajo && (
        <section className="rounded-2xl border border-[#E7E3DA] bg-white p-5 shadow-sm">
          <div className="mb-4 flex flex-wrap items-center justify-between gap-3 border-b border-[#E7E3DA] pb-3">
            <div className="flex items-center gap-2">
              <Hammer className="size-5 text-[#293A32]" />
              <div>
                <h2 className="font-semibold text-[#293A32]">
                  Ficha Técnica de Despiece — {pedidoActivo.ordenTrabajo.codigo}
                </h2>
                <p className="text-xs text-[#7A7A72]">
                  Pedido {pedidoActivo.codigo} · {pedidoActivo.tipoMueble} · Cliente:{' '}
                  {pedidoActivo.clienteNombre}
                </p>
              </div>
            </div>
            <button
              type="button"
              onClick={() => window.print()}
              className="inline-flex items-center gap-1.5 rounded-xl border border-[#E7E3DA] px-3 py-1.5 text-xs font-medium text-[#293A32] hover:bg-[#FBF9F5]"
            >
              <Printer className="size-4" /> Imprimir ficha
            </button>
          </div>

          <p className="mb-4 rounded-xl bg-[#FBF9F5] p-3 text-xs text-[#292A27]">
            <strong>Notas técnicas:</strong> {pedidoActivo.ordenTrabajo.notasTecnicas}
          </p>

          <div className="overflow-x-auto">
            <table className="w-full text-left text-xs">
              <thead className="border-b border-[#E7E3DA] text-[#7A7A72]">
                <tr>
                  <th className="py-2 pr-3">Pieza</th>
                  <th className="py-2 pr-3">Cant.</th>
                  <th className="py-2 pr-3">Largo (cm)</th>
                  <th className="py-2 pr-3">Ancho (cm)</th>
                  <th className="py-2 pr-3">Canteado</th>
                  <th className="py-2 text-right">Acción</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-[#E7E3DA]">
                {pedidoActivo.ordenTrabajo.piezas.map((pz) => (
                  <tr key={pz.id}>
                    <td className="py-2 pr-3 font-medium text-[#293A32]">{pz.nombre}</td>
                    <td className="py-2 pr-3">{pz.cantidad}</td>
                    <td className="py-2 pr-3">{pz.largoCm}</td>
                    <td className="py-2 pr-3">{pz.anchoCm}</td>
                    <td className="py-2 pr-3 text-[#7A7A72]">{pz.canto}</td>
                    <td className="py-2 text-right">
                      <button
                        type="button"
                        disabled={!puedeOperar}
                        onClick={() => handleEliminarPieza(pz.id)}
                        className="rounded p-1 text-red-600 hover:bg-red-50 disabled:cursor-not-allowed disabled:opacity-40"
                        title="Eliminar pieza"
                      >
                        <Trash2 className="size-3.5" />
                      </button>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>

          <form
            onSubmit={handleAgregarPieza}
            className="mt-4 grid gap-2 border-t border-[#E7E3DA] pt-4 sm:grid-cols-6"
          >
            <input
              type="text"
              placeholder="Nueva pieza (ej. Zócalo)"
              value={piezaNombre}
              onChange={(e) => setPiezaNombre(e.target.value)}
              className="rounded-lg border border-[#E7E3DA] px-2.5 py-1.5 text-xs sm:col-span-2"
            />
            <input
              type="number"
              min={1}
              value={piezaCant}
              onChange={(e) => setPiezaCant(Number(e.target.value))}
              placeholder="Cant."
              className="rounded-lg border border-[#E7E3DA] px-2.5 py-1.5 text-xs"
            />
            <input
              type="number"
              min={1}
              value={piezaLargo}
              onChange={(e) => setPiezaLargo(Number(e.target.value))}
              placeholder="Largo cm"
              className="rounded-lg border border-[#E7E3DA] px-2.5 py-1.5 text-xs"
            />
            <input
              type="number"
              min={1}
              value={piezaAncho}
              onChange={(e) => setPiezaAncho(Number(e.target.value))}
              placeholder="Ancho cm"
              className="rounded-lg border border-[#E7E3DA] px-2.5 py-1.5 text-xs"
            />
            <button
              type="submit"
              disabled={!puedeOperar}
              className="inline-flex items-center justify-center gap-1 rounded-lg bg-[#A37754] px-3 py-1.5 text-xs font-medium text-white hover:bg-[#8c6445] disabled:cursor-not-allowed disabled:opacity-45"
            >
              <Plus className="size-3.5" /> Añadir
            </button>
          </form>
        </section>
      )}
    </div>
  )
}
