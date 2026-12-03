import { useEffect, useMemo, useState } from 'react'
import { Calculator, CheckCircle2, ArrowRight } from 'lucide-react'
import { calcularCotizacionParametrica } from '../domain/reglasNegocio'
import { tienePermiso } from '../domain/permisos'
import { cargarEstado, crearCotizacionLocal } from '../data/store'
import type { Cotizacion } from '../domain/types'
import { useUsuarioActivo } from './useUsuarioActivo'
import { BannerRBAC } from './BannerRBAC'

export function CotizadorApp() {
  const usuario = useUsuarioActivo()
  const puedeCotizar = tienePermiso(usuario.rol, 'COTIZAR')
  const [cotizaciones, setCotizaciones] = useState<Cotizacion[]>([])
  const [clienteNombre, setClienteNombre] = useState('')
  const [clienteDocumento, setClienteDocumento] = useState('')
  const [tipoMueble, setTipoMueble] = useState('Ropero a medida')
  const [colorMelamina, setColorMelamina] = useState('Roble Santana 18mm')

  const [altoCm, setAltoCm] = useState(210)
  const [anchoCm, setAnchoCm] = useState(160)
  const [fondoCm, setFondoCm] = useState(55)
  const [cantidadPlanchas, setCantidadPlanchas] = useState(3)
  const [costoPlancha, setCostoPlancha] = useState(195)
  const [porcMerma, setPorcMerma] = useState(10)
  const [costoHerrajes, setCostoHerrajes] = useState(150)
  const [costoAdicionales, setCostoAdicionales] = useState(80)
  const [costoManoObra, setCostoManoObra] = useState(350)
  const [porcMargenGanancia, setPorcMargenGanancia] = useState(30)

  const [mensaje, setMensaje] = useState<string | null>(null)

  useEffect(() => {
    setCotizaciones(cargarEstado().cotizaciones)
  }, [])

  const resultado = useMemo(
    () =>
      calcularCotizacionParametrica({
        altoCm,
        anchoCm,
        fondoCm,
        cantidadPlanchas,
        costoPlancha,
        porcMerma,
        costoHerrajes,
        costoAdicionales,
        costoManoObra,
        porcMargenGanancia,
      }),
    [
      altoCm,
      anchoCm,
      fondoCm,
      cantidadPlanchas,
      costoPlancha,
      porcMerma,
      costoHerrajes,
      costoAdicionales,
      costoManoObra,
      porcMargenGanancia,
    ]
  )

  function handleGuardar(e: React.FormEvent) {
    e.preventDefault()
    if (!puedeCotizar) return
    if (!clienteNombre.trim() || !clienteDocumento.trim()) {
      setMensaje('Ingresa el nombre y DNI/RUC del cliente.')
      return
    }
    const nueva = crearCotizacionLocal({
      clienteNombre,
      clienteDocumento,
      tipoMueble,
      colorMelamina,
      parametros: {
        altoCm,
        anchoCm,
        fondoCm,
        cantidadPlanchas,
        costoPlancha,
        porcMerma,
        costoHerrajes,
        costoAdicionales,
        costoManoObra,
        porcMargenGanancia,
      },
    })
    setCotizaciones(cargarEstado().cotizaciones)
    setMensaje(`Cotización ${nueva.codigo} guardada (válida hasta ${nueva.validaHasta}).`)
    setClienteNombre('')
    setClienteDocumento('')
  }

  return (
    <div>
      {!puedeCotizar && <BannerRBAC rol={usuario.rol} accion="COTIZAR" />}
      <div className="grid gap-6 lg:grid-cols-5">
      <form
        onSubmit={handleGuardar}
        className="space-y-5 rounded-2xl border border-[#E7E3DA] bg-white p-5 shadow-sm lg:col-span-3"
      >
        <div className="flex items-center justify-between border-b border-[#E7E3DA] pb-3">
          <div className="flex items-center gap-2">
            <Calculator className="size-5 text-[#A37754]" />
            <h2 className="font-semibold text-[#293A32]">Parámetros del mueble</h2>
          </div>
          <span className="rounded-full bg-[#F3EEE6] px-2.5 py-0.5 text-[11px] font-medium text-[#A37754]">
            RN-KOK-01
          </span>
        </div>

        <div className="grid gap-3 sm:grid-cols-2">
          <label className="text-xs font-medium text-[#292A27]">
            Cliente / Razón Social
            <input
              type="text"
              required
              value={clienteNombre}
              onChange={(e) => setClienteNombre(e.target.value)}
              placeholder="Ej. Juan Pérez Mamani"
              className="mt-1 w-full rounded-xl border border-[#E7E3DA] px-3 py-2 text-sm"
            />
          </label>
          <label className="text-xs font-medium text-[#292A27]">
            DNI (8) o RUC (11)
            <input
              type="text"
              required
              value={clienteDocumento}
              onChange={(e) => setClienteDocumento(e.target.value)}
              placeholder="45821903"
              className="mt-1 w-full rounded-xl border border-[#E7E3DA] px-3 py-2 text-sm"
            />
          </label>
          <label className="text-xs font-medium text-[#292A27]">
            Tipo de mueble
            <input
              type="text"
              value={tipoMueble}
              onChange={(e) => setTipoMueble(e.target.value)}
              className="mt-1 w-full rounded-xl border border-[#E7E3DA] px-3 py-2 text-sm"
            />
          </label>
          <label className="text-xs font-medium text-[#292A27]">
            Color / Melamina
            <input
              type="text"
              value={colorMelamina}
              onChange={(e) => setColorMelamina(e.target.value)}
              className="mt-1 w-full rounded-xl border border-[#E7E3DA] px-3 py-2 text-sm"
            />
          </label>
        </div>

        <div className="grid grid-cols-3 gap-3">
          <label className="text-xs font-medium">
            Alto (cm)
            <input
              type="number"
              min={20}
              value={altoCm}
              onChange={(e) => setAltoCm(Number(e.target.value))}
              className="mt-1 w-full rounded-xl border border-[#E7E3DA] px-3 py-2 text-sm"
            />
          </label>
          <label className="text-xs font-medium">
            Ancho (cm)
            <input
              type="number"
              min={20}
              value={anchoCm}
              onChange={(e) => setAnchoCm(Number(e.target.value))}
              className="mt-1 w-full rounded-xl border border-[#E7E3DA] px-3 py-2 text-sm"
            />
          </label>
          <label className="text-xs font-medium">
            Fondo (cm)
            <input
              type="number"
              min={15}
              value={fondoCm}
              onChange={(e) => setFondoCm(Number(e.target.value))}
              className="mt-1 w-full rounded-xl border border-[#E7E3DA] px-3 py-2 text-sm"
            />
          </label>
        </div>

        <div className="grid gap-3 sm:grid-cols-3">
          <label className="text-xs font-medium">
            Planchas (und)
            <input
              type="number"
              min={1}
              step="0.5"
              value={cantidadPlanchas}
              onChange={(e) => setCantidadPlanchas(Number(e.target.value))}
              className="mt-1 w-full rounded-xl border border-[#E7E3DA] px-3 py-2 text-sm"
            />
          </label>
          <label className="text-xs font-medium">
            Costo plancha (S/)
            <input
              type="number"
              min={0}
              value={costoPlancha}
              onChange={(e) => setCostoPlancha(Number(e.target.value))}
              className="mt-1 w-full rounded-xl border border-[#E7E3DA] px-3 py-2 text-sm"
            />
          </label>
          <label className="text-xs font-medium">
            % Merma
            <input
              type="number"
              min={0}
              max={50}
              value={porcMerma}
              onChange={(e) => setPorcMerma(Number(e.target.value))}
              className="mt-1 w-full rounded-xl border border-[#E7E3DA] px-3 py-2 text-sm"
            />
          </label>
          <label className="text-xs font-medium">
            Herrajes (S/)
            <input
              type="number"
              min={0}
              value={costoHerrajes}
              onChange={(e) => setCostoHerrajes(Number(e.target.value))}
              className="mt-1 w-full rounded-xl border border-[#E7E3DA] px-3 py-2 text-sm"
            />
          </label>
          <label className="text-xs font-medium">
            Adicionales / LED (S/)
            <input
              type="number"
              min={0}
              value={costoAdicionales}
              onChange={(e) => setCostoAdicionales(Number(e.target.value))}
              className="mt-1 w-full rounded-xl border border-[#E7E3DA] px-3 py-2 text-sm"
            />
          </label>
          <label className="text-xs font-medium">
            Mano de obra (S/)
            <input
              type="number"
              min={0}
              value={costoManoObra}
              onChange={(e) => setCostoManoObra(Number(e.target.value))}
              className="mt-1 w-full rounded-xl border border-[#E7E3DA] px-3 py-2 text-sm"
            />
          </label>
        </div>

        <label className="block text-xs font-medium">
          % Margen de ganancia ({porcMargenGanancia}%)
          <input
            type="range"
            min={10}
            max={60}
            value={porcMargenGanancia}
            onChange={(e) => setPorcMargenGanancia(Number(e.target.value))}
            className="mt-2 w-full accent-[#293A32]"
          />
        </label>

        {mensaje && (
          <div className="flex items-center gap-2 rounded-xl bg-[#EEF5F0] px-3 py-2 text-xs font-medium text-[#293A32]">
            <CheckCircle2 className="size-4 text-[#4F8A5B]" />
            <span>{mensaje}</span>
          </div>
        )}

        <button
          type="submit"
          disabled={!puedeCotizar}
          className="w-full rounded-xl bg-[#293A32] px-4 py-2.5 text-sm font-medium text-white transition hover:bg-[#1f2c26] disabled:cursor-not-allowed disabled:opacity-45"
        >
          {puedeCotizar ? 'Guardar cotización' : 'Sin permiso para guardar (RBAC)'}
        </button>
      </form>

      <div className="space-y-5 lg:col-span-2">
        <div className="rounded-2xl bg-[#293A32] p-5 text-white shadow-sm">
          <p className="text-xs uppercase tracking-wider text-[#D9B68F]">
            Cálculo en tiempo real (RN-KOK-01)
          </p>
          <p className="mt-2 text-3xl font-bold">
            S/ {resultado.precioVenta.toFixed(2)}
          </p>
          <p className="mt-1 text-xs text-white/75">
            Anticipo mínimo 50% (RN-KOK-02):{' '}
            <strong className="text-[#D9B68F]">
              S/ {resultado.anticipoMinimo50.toFixed(2)}
            </strong>
          </p>

          <dl className="mt-4 space-y-2 border-t border-white/15 pt-4 text-xs">
            <div className="flex justify-between">
              <dt className="text-white/75">Planchas + {porcMerma}% merma</dt>
              <dd>S/ {resultado.costoPlanchasConMerma.toFixed(2)}</dd>
            </div>
            <div className="flex justify-between">
              <dt className="text-white/75">Herrajes + Adicionales + M. Obra</dt>
              <dd>
                S/ {(costoHerrajes + costoAdicionales + costoManoObra).toFixed(2)}
              </dd>
            </div>
            <div className="flex justify-between">
              <dt className="text-white/75">Costo total producción</dt>
              <dd>S/ {resultado.costoTotalProduccion.toFixed(2)}</dd>
            </div>
            <div className="flex justify-between font-medium text-[#D9B68F]">
              <dt>Margen ({porcMargenGanancia}%)</dt>
              <dd>+ S/ {resultado.margenGananciaMonto.toFixed(2)}</dd>
            </div>
          </dl>
        </div>

        <div className="rounded-2xl border border-[#E7E3DA] bg-white p-5 shadow-sm">
          <div className="mb-3 flex items-center justify-between">
            <h3 className="text-sm font-semibold text-[#293A32]">
              Cotizaciones recientes ({cotizaciones.length})
            </h3>
            <a
              href="/caja"
              className="inline-flex items-center gap-1 text-xs font-medium text-[#4F8A5B] hover:underline"
            >
              Ir a Caja <ArrowRight className="size-3.5" />
            </a>
          </div>
          <div className="space-y-2.5">
            {cotizaciones.map((c) => (
              <div
                key={c.id}
                className="rounded-xl border border-[#E7E3DA] bg-[#FBF9F5] p-3 text-xs"
              >
                <div className="flex items-center justify-between font-semibold text-[#293A32]">
                  <span>{c.codigo}</span>
                  <span>S/ {c.resultado.precioVenta.toFixed(2)}</span>
                </div>
                <p className="mt-0.5 text-[#292A27]">
                  {c.clienteNombre} · {c.tipoMueble}
                </p>
                <div className="mt-1 flex items-center justify-between text-[11px] text-[#7A7A72]">
                  <span>
                    {c.parametros.altoCm}×{c.parametros.anchoCm}×
                    {c.parametros.fondoCm} cm
                  </span>
                  {c.convertidaAPedidoId ? (
                    <span className="rounded bg-[#EEF5F0] px-1.5 py-0.5 font-medium text-[#4F8A5B]">
                      Convertida a pedido
                    </span>
                  ) : (
                    <span className="rounded bg-[#F3EEE6] px-1.5 py-0.5 font-medium text-[#A37754]">
                      Pendiente anticipo
                    </span>
                  )}
                </div>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
    </div>
  )
}
