import { useEffect, useState } from 'react'
import { AlertTriangle, Boxes, Minus, Plus, Scissors } from 'lucide-react'
import {
  ajustarStockInsumo,
  cargarEstado,
  registrarRetazoLocal,
} from '../data/store'
import type { MaterialInsumo, Retazo } from '../domain/types'

export function InventarioApp() {
  const [insumos, setInsumos] = useState<MaterialInsumo[]>([])
  const [retazos, setRetazos] = useState<Retazo[]>([])

  const [matDesc, setMatDesc] = useState('Melamina Roble Santana 18mm')
  const [largoM, setLargoM] = useState(0.8)
  const [anchoM, setAnchoM] = useState(0.6)
  const [origenOT, setOrigenOT] = useState('OT-2026-0001')

  function refrescar() {
    const st = cargarEstado()
    setInsumos(st.insumos)
    setRetazos(st.retazos)
  }

  useEffect(() => {
    refrescar()
  }, [])

  const alertas = insumos.filter((i) => i.stockActual <= i.stockMinimo)

  function handleAjuste(id: string, delta: number) {
    ajustarStockInsumo(id, delta)
    refrescar()
  }

  function handleRetazo(e: React.FormEvent) {
    e.preventDefault()
    if (!matDesc.trim()) return
    registrarRetazoLocal({
      materialDescripcion: matDesc,
      largoM,
      anchoM,
      origenOrdenCodigo: origenOT,
    })
    refrescar()
  }

  return (
    <div className="space-y-6">
      {alertas.length > 0 && (
        <div className="rounded-2xl border border-amber-300 bg-amber-50 p-4 text-xs text-amber-900">
          <div className="flex items-center gap-2 font-semibold">
            <AlertTriangle className="size-4 text-amber-600" />
            <span>
              Alertas de Stock Mínimo Activas ({alertas.length}) — RF-007
            </span>
          </div>
          <ul className="mt-2 list-disc space-y-1 pl-5">
            {alertas.map((a) => (
              <li key={a.id}>
                <strong>{a.codigo}</strong> ({a.descripcion}): stock actual{' '}
                <strong>{a.stockActual}</strong> / mínimo {a.stockMinimo} {a.unidad}
              </li>
            ))}
          </ul>
        </div>
      )}

      <div className="grid gap-6 lg:grid-cols-5">
        <section className="rounded-2xl border border-[#E7E3DA] bg-white p-5 shadow-sm lg:col-span-3">
          <div className="mb-4 flex items-center gap-2 border-b border-[#E7E3DA] pb-3">
            <Boxes className="size-5 text-[#4F8A5B]" />
            <h2 className="font-semibold text-[#293A32]">
              Catálogo de Insumos y Semáforo de Stock
            </h2>
          </div>

          <div className="space-y-2.5">
            {insumos.map((i) => {
              const critico = i.stockActual <= i.stockMinimo
              return (
                <div
                  key={i.id}
                  className="flex flex-wrap items-center justify-between gap-3 rounded-xl border border-[#E7E3DA] bg-[#FBF9F5] p-3 text-xs"
                >
                  <div>
                    <div className="flex items-center gap-2">
                      <span className="font-semibold text-[#293A32]">{i.codigo}</span>
                      <span
                        className={`rounded-full px-2 py-0.5 text-[10px] font-semibold ${
                          critico
                            ? 'bg-red-100 text-red-700'
                            : 'bg-[#EEF5F0] text-[#4F8A5B]'
                        }`}
                      >
                        {critico ? 'STOCK CRÍTICO' : 'OK'}
                      </span>
                    </div>
                    <p className="mt-0.5 text-[#292A27]">{i.descripcion}</p>
                    <p className="text-[11px] text-[#7A7A72]">
                      Mínimo: {i.stockMinimo} {i.unidad} · Costo: S/ {i.precioCosto}
                    </p>
                  </div>

                  <div className="flex items-center gap-2">
                    <button
                      type="button"
                      onClick={() => handleAjuste(i.id, -1)}
                      className="rounded-lg border border-[#E7E3DA] bg-white p-1.5 hover:bg-red-50"
                      aria-label="Restar 1"
                    >
                      <Minus className="size-3.5" />
                    </button>
                    <span className="w-10 text-center text-sm font-bold text-[#293A32]">
                      {i.stockActual}
                    </span>
                    <button
                      type="button"
                      onClick={() => handleAjuste(i.id, 1)}
                      className="rounded-lg border border-[#E7E3DA] bg-white p-1.5 hover:bg-[#EEF5F0]"
                      aria-label="Sumar 1"
                    >
                      <Plus className="size-3.5" />
                    </button>
                  </div>
                </div>
              )
            })}
          </div>
        </section>

        <section className="rounded-2xl border border-[#E7E3DA] bg-white p-5 shadow-sm lg:col-span-2">
          <div className="mb-4 flex items-center justify-between border-b border-[#E7E3DA] pb-3">
            <div className="flex items-center gap-2">
              <Scissors className="size-5 text-[#A37754]" />
              <h2 className="font-semibold text-[#293A32]">Control de Retazos</h2>
            </div>
            <span className="rounded-full bg-[#F3EEE6] px-2 py-0.5 text-[10px] font-medium text-[#A37754]">
              RN-KOK-03
            </span>
          </div>

          <form onSubmit={handleRetazo} className="space-y-3 border-b border-[#E7E3DA] pb-4">
            <p className="text-[11px] text-[#7A7A72]">
              Regla: mayor a <strong>0.50m × 0.50m</strong> ={' '}
              <code>RETAZO_REAPROVECHABLE</code>; menor o igual = <code>MERMA_DESECHO</code>.
            </p>
            <input
              type="text"
              value={matDesc}
              onChange={(e) => setMatDesc(e.target.value)}
              placeholder="Material"
              className="w-full rounded-xl border border-[#E7E3DA] px-3 py-1.5 text-xs"
            />
            <div className="grid grid-cols-3 gap-2">
              <label className="text-[11px]">
                Largo (m)
                <input
                  type="number"
                  step="0.05"
                  min={0.05}
                  value={largoM}
                  onChange={(e) => setLargoM(Number(e.target.value))}
                  className="mt-1 w-full rounded-lg border border-[#E7E3DA] px-2 py-1 text-xs"
                />
              </label>
              <label className="text-[11px]">
                Ancho (m)
                <input
                  type="number"
                  step="0.05"
                  min={0.05}
                  value={anchoM}
                  onChange={(e) => setAnchoM(Number(e.target.value))}
                  className="mt-1 w-full rounded-lg border border-[#E7E3DA] px-2 py-1 text-xs"
                />
              </label>
              <label className="text-[11px]">
                OT origen
                <input
                  type="text"
                  value={origenOT}
                  onChange={(e) => setOrigenOT(e.target.value)}
                  className="mt-1 w-full rounded-lg border border-[#E7E3DA] px-2 py-1 text-xs"
                />
              </label>
            </div>
            <button
              type="submit"
              className="w-full rounded-xl bg-[#293A32] px-3 py-2 text-xs font-medium text-white hover:bg-[#1f2c26]"
            >
              Clasificar y registrar retazo
            </button>
          </form>

          <div className="mt-4 space-y-2">
            {retazos.map((r) => (
              <div
                key={r.id}
                className="rounded-xl border border-[#E7E3DA] bg-[#FBF9F5] p-2.5 text-xs"
              >
                <div className="flex items-center justify-between gap-2">
                  <strong className="text-[#293A32]">
                    {r.largoM}m × {r.anchoM}m
                  </strong>
                  <span
                    className={`rounded-full px-2 py-0.5 text-[10px] font-semibold ${
                      r.clasificacion === 'RETAZO_REAPROVECHABLE'
                        ? 'bg-[#EEF5F0] text-[#4F8A5B]'
                        : 'bg-neutral-200 text-neutral-700'
                    }`}
                  >
                    {r.clasificacion}
                  </span>
                </div>
                <p className="mt-0.5 text-[11px] text-[#7A7A72]">
                  {r.materialDescripcion} {r.origenOrdenCodigo ? `· ${r.origenOrdenCodigo}` : ''}
                </p>
              </div>
            ))}
          </div>
        </section>
      </div>
    </div>
  )
}
