import { useEffect, useState } from 'react'
import { CheckCircle2, Search } from 'lucide-react'
import { cargarEstado } from '../data/store'
import {
  ETIQUETA_ESTADO,
  FLUJO_ESTADOS_PEDIDO,
  porcentajeAvancePedido,
} from '../domain/reglasNegocio'
import type { Pedido } from '../domain/types'

export function RastreoApp() {
  const [query, setQuery] = useState('KOKI-2026')
  const [pedidos, setPedidos] = useState<Pedido[]>([])
  const [resultado, setResultado] = useState<Pedido | null>(null)
  const [buscado, setBuscado] = useState(false)

  useEffect(() => {
    const st = cargarEstado()
    setPedidos(st.pedidos)
    const inicial = st.pedidos[0] ?? null
    if (inicial) {
      setQuery(inicial.codigoSeguimiento)
      setResultado(inicial)
      setBuscado(true)
    }
  }, [])

  function handleBuscar(e: React.FormEvent) {
    e.preventDefault()
    const q = query.trim().toLowerCase()
    const match = pedidos.find(
      (p) =>
        p.codigoSeguimiento.toLowerCase() === q ||
        p.codigo.toLowerCase() === q ||
        p.clienteDocumento.toLowerCase() === q
    )
    setResultado(match ?? null)
    setBuscado(true)
  }

  return (
    <div className="mx-auto max-w-2xl space-y-6">
      <form
        onSubmit={handleBuscar}
        className="flex gap-2 rounded-2xl border border-[#E7E3DA] bg-white p-3 shadow-sm"
      >
        <input
          type="text"
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          placeholder="Ingresa código (ej. KOKI-2026) o DNI/RUC"
          className="flex-1 rounded-xl border border-[#E7E3DA] px-3 py-2 text-sm"
        />
        <button
          type="submit"
          className="inline-flex items-center gap-1.5 rounded-xl bg-[#293A32] px-4 py-2 text-sm font-medium text-white hover:bg-[#1f2c26]"
        >
          <Search className="size-4" /> Consultar
        </button>
      </form>

      {buscado && !resultado && (
        <div className="rounded-2xl border border-[#E7E3DA] bg-white p-6 text-center text-sm text-[#7A7A72]">
          No encontramos ningún pedido con <strong>{query}</strong>. Prueba con{' '}
          <code>KOKI-2026</code> o <code>45821903</code>.
        </div>
      )}

      {resultado && (
        <div className="rounded-2xl border border-[#E7E3DA] bg-white p-6 shadow-sm">
          <div className="flex flex-wrap items-center justify-between gap-2 border-b border-[#E7E3DA] pb-4">
            <div>
              <p className="text-xs text-[#7A7A72]">
                Código de seguimiento: <strong>{resultado.codigoSeguimiento}</strong>
              </p>
              <h2 className="mt-0.5 text-lg font-semibold text-[#293A32]">
                {resultado.tipoMueble}
              </h2>
              <p className="text-xs text-[#7A7A72]">Cliente: {resultado.clienteNombre}</p>
            </div>
            <div className="text-right">
              <span className="inline-block rounded-full bg-[#EEF5F0] px-3 py-1 text-xs font-semibold text-[#4F8A5B]">
                {ETIQUETA_ESTADO[resultado.estado]}
              </span>
              <p className="mt-1 text-[11px] text-[#7A7A72]">
                Entrega estimada: <strong>{resultado.fechaEntregaEstimada}</strong>
              </p>
            </div>
          </div>

          <div className="mt-5">
            <div className="mb-1.5 flex justify-between text-xs font-medium text-[#293A32]">
              <span>Progreso de fabricación</span>
              <span>{porcentajeAvancePedido(resultado.estado)}%</span>
            </div>
            <div className="h-3 overflow-hidden rounded-full bg-[#E7E3DA]">
              <div
                className="h-full rounded-full bg-[#4F8A5B] transition-all"
                style={{ width: `${porcentajeAvancePedido(resultado.estado)}%` }}
              />
            </div>
          </div>

          <ol className="mt-6 space-y-2.5">
            {FLUJO_ESTADOS_PEDIDO.map((est, idx) => {
              const actualIdx = FLUJO_ESTADOS_PEDIDO.indexOf(resultado.estado)
              const completado = idx <= actualIdx
              return (
                <li key={est} className="flex items-center gap-2.5 text-xs">
                  <CheckCircle2
                    className={`size-4 shrink-0 ${
                      completado ? 'text-[#4F8A5B]' : 'text-[#E7E3DA]'
                    }`}
                  />
                  <span
                    className={
                      completado
                        ? 'font-medium text-[#293A32]'
                        : 'text-[#7A7A72]'
                    }
                  >
                    {ETIQUETA_ESTADO[est]}
                  </span>
                </li>
              )
            })}
          </ol>

          <p className="mt-5 border-t border-[#E7E3DA] pt-3 text-[11px] text-[#7A7A72]">
            Portal público RF-006: muestra el estado del pedido sin exponer información financiera interna.
          </p>
        </div>
      )}
    </div>
  )
}
