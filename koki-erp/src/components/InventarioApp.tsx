import { useEffect, useMemo, useState } from 'react'
import {
  AlertTriangle,
  Boxes,
  Minus,
  Pencil,
  Plus,
  Scissors,
  Search,
  Trash2,
  X,
} from 'lucide-react'
import {
  actualizarInsumoLocal,
  ajustarStockInsumo,
  cargarEstado,
  crearInsumoLocal,
  eliminarInsumoLocal,
  eliminarRetazoLocal,
  registrarRetazoLocal,
} from '../data/store'
import { tienePermiso } from '../domain/permisos'
import type { CategoriaInsumo, MaterialInsumo, Retazo } from '../domain/types'
import { useUsuarioActivo } from './useUsuarioActivo'
import { BannerRBAC } from './BannerRBAC'

const CATEGORIAS: CategoriaInsumo[] = [
  'MELAMINA',
  'HERRAJES',
  'ILUMINACION',
  'ACABADOS',
]

export function InventarioApp() {
  const usuario = useUsuarioActivo()
  const puedeGestionar = tienePermiso(usuario.rol, 'GESTIONAR_INVENTARIO')
  const puedeRetazos = tienePermiso(usuario.rol, 'REGISTRAR_RETAZOS')

  const [insumos, setInsumos] = useState<MaterialInsumo[]>([])
  const [retazos, setRetazos] = useState<Retazo[]>([])

  // Filtros
  const [busqueda, setBusqueda] = useState('')
  const [filtroCat, setFiltroCat] = useState<'TODAS' | CategoriaInsumo>('TODAS')

  // Formulario CRUD Insumo
  const [mostrarForm, setMostrarForm] = useState(false)
  const [editandoId, setEditandoId] = useState<string | null>(null)
  const [codigo, setCodigo] = useState('')
  const [descripcion, setDescripcion] = useState('')
  const [categoria, setCategoria] = useState<CategoriaInsumo>('MELAMINA')
  const [unidad, setUnidad] = useState('PLANCHA')
  const [precioCosto, setPrecioCosto] = useState(180)
  const [stockActual, setStockActual] = useState(10)
  const [stockMinimo, setStockMinimo] = useState(5)

  // Formulario Retazo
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

  const insumosFiltrados = useMemo(() => {
    const q = busqueda.trim().toLowerCase()
    return insumos.filter((i) => {
      const okCat = filtroCat === 'TODAS' || i.categoria === filtroCat
      const okQ =
        !q ||
        i.codigo.toLowerCase().includes(q) ||
        i.descripcion.toLowerCase().includes(q)
      return okCat && okQ
    })
  }, [insumos, busqueda, filtroCat])

  function limpiarForm() {
    setEditandoId(null)
    setCodigo('')
    setDescripcion('')
    setCategoria('MELAMINA')
    setUnidad('PLANCHA')
    setPrecioCosto(180)
    setStockActual(10)
    setStockMinimo(5)
    setMostrarForm(false)
  }

  function abrirCrear() {
    limpiarForm()
    setMostrarForm(true)
  }

  function abrirEditar(item: MaterialInsumo) {
    setEditandoId(item.id)
    setCodigo(item.codigo)
    setDescripcion(item.descripcion)
    setCategoria(item.categoria)
    setUnidad(item.unidad)
    setPrecioCosto(item.precioCosto)
    setStockActual(item.stockActual)
    setStockMinimo(item.stockMinimo)
    setMostrarForm(true)
  }

  function handleGuardarInsumo(e: React.FormEvent) {
    e.preventDefault()
    if (!puedeGestionar || !descripcion.trim()) return

    if (editandoId) {
      actualizarInsumoLocal(editandoId, {
        codigo,
        descripcion,
        categoria,
        unidad,
        precioCosto,
        stockActual,
        stockMinimo,
      })
    } else {
      crearInsumoLocal({
        codigo,
        descripcion,
        categoria,
        unidad,
        precioCosto,
        stockActual,
        stockMinimo,
      })
    }
    limpiarForm()
    refrescar()
  }

  function handleEliminarInsumo(item: MaterialInsumo) {
    if (!puedeGestionar) return
    if (window.confirm(`¿Eliminar el insumo ${item.codigo} (${item.descripcion})?`)) {
      eliminarInsumoLocal(item.id)
      if (editandoId === item.id) limpiarForm()
      refrescar()
    }
  }

  function handleAjuste(id: string, delta: number) {
    if (!puedeGestionar) return
    ajustarStockInsumo(id, delta)
    refrescar()
  }

  function handleRetazo(e: React.FormEvent) {
    e.preventDefault()
    if (!puedeRetazos || !matDesc.trim()) return
    registrarRetazoLocal({
      materialDescripcion: matDesc,
      largoM,
      anchoM,
      origenOrdenCodigo: origenOT,
    })
    refrescar()
  }

  function handleEliminarRetazo(id: string) {
    if (!puedeGestionar) return
    eliminarRetazoLocal(id)
    refrescar()
  }

  return (
    <div className="space-y-6">
      {!puedeGestionar && (
        <BannerRBAC rol={usuario.rol} accion="GESTIONAR_INVENTARIO" />
      )}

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
          <div className="mb-4 flex flex-wrap items-center justify-between gap-2 border-b border-[#E7E3DA] pb-3">
            <div className="flex items-center gap-2">
              <Boxes className="size-5 text-[#4F8A5B]" />
              <h2 className="font-semibold text-[#293A32]">
                Catálogo de Insumos ({insumosFiltrados.length})
              </h2>
            </div>
            <button
              type="button"
              disabled={!puedeGestionar}
              onClick={mostrarForm ? limpiarForm : abrirCrear}
              className="inline-flex items-center gap-1 rounded-xl bg-[#293A32] px-3 py-1.5 text-xs font-medium text-white hover:bg-[#1f2c26] disabled:cursor-not-allowed disabled:opacity-45"
            >
              {mostrarForm ? (
                <>
                  <X className="size-3.5" /> Cancelar
                </>
              ) : (
                <>
                  <Plus className="size-3.5" /> Nuevo insumo
                </>
              )}
            </button>
          </div>

          {mostrarForm && puedeGestionar && (
            <form
              onSubmit={handleGuardarInsumo}
              className="mb-5 space-y-3 rounded-xl border border-[#A37754]/40 bg-[#FBF9F5] p-4"
            >
              <p className="text-xs font-semibold text-[#293A32]">
                {editandoId ? 'Editar insumo existente' : 'Registrar nuevo insumo'}
              </p>
              <div className="grid gap-2.5 sm:grid-cols-2">
                <label className="text-[11px] font-medium">
                  Código (opcional)
                  <input
                    type="text"
                    value={codigo}
                    onChange={(e) => setCodigo(e.target.value)}
                    placeholder="Ej. MEL-NEG-18"
                    className="mt-1 w-full rounded-lg border border-[#E7E3DA] bg-white px-2.5 py-1.5 text-xs"
                  />
                </label>
                <label className="text-[11px] font-medium">
                  Categoría
                  <select
                    value={categoria}
                    onChange={(e) => setCategoria(e.target.value as CategoriaInsumo)}
                    className="mt-1 w-full rounded-lg border border-[#E7E3DA] bg-white px-2.5 py-1.5 text-xs"
                  >
                    {CATEGORIAS.map((c) => (
                      <option key={c} value={c}>
                        {c}
                      </option>
                    ))}
                  </select>
                </label>
                <label className="text-[11px] font-medium sm:col-span-2">
                  Descripción
                  <input
                    type="text"
                    required
                    value={descripcion}
                    onChange={(e) => setDescripcion(e.target.value)}
                    placeholder="Ej. Plancha Melamina Negro Mate 18mm"
                    className="mt-1 w-full rounded-lg border border-[#E7E3DA] bg-white px-2.5 py-1.5 text-xs"
                  />
                </label>
                <label className="text-[11px] font-medium">
                  Unidad
                  <input
                    type="text"
                    value={unidad}
                    onChange={(e) => setUnidad(e.target.value)}
                    placeholder="PLANCHA / PAR / METRO"
                    className="mt-1 w-full rounded-lg border border-[#E7E3DA] bg-white px-2.5 py-1.5 text-xs"
                  />
                </label>
                <label className="text-[11px] font-medium">
                  Precio costo (S/)
                  <input
                    type="number"
                    min={0}
                    step="0.5"
                    value={precioCosto}
                    onChange={(e) => setPrecioCosto(Number(e.target.value))}
                    className="mt-1 w-full rounded-lg border border-[#E7E3DA] bg-white px-2.5 py-1.5 text-xs"
                  />
                </label>
                <label className="text-[11px] font-medium">
                  Stock actual
                  <input
                    type="number"
                    min={0}
                    value={stockActual}
                    onChange={(e) => setStockActual(Number(e.target.value))}
                    className="mt-1 w-full rounded-lg border border-[#E7E3DA] bg-white px-2.5 py-1.5 text-xs"
                  />
                </label>
                <label className="text-[11px] font-medium">
                  Stock mínimo (alerta)
                  <input
                    type="number"
                    min={0}
                    value={stockMinimo}
                    onChange={(e) => setStockMinimo(Number(e.target.value))}
                    className="mt-1 w-full rounded-lg border border-[#E7E3DA] bg-white px-2.5 py-1.5 text-xs"
                  />
                </label>
              </div>
              <div className="flex justify-end gap-2 pt-1">
                <button
                  type="button"
                  onClick={limpiarForm}
                  className="rounded-lg border border-[#E7E3DA] bg-white px-3 py-1.5 text-xs text-[#7A7A72]"
                >
                  Cancelar
                </button>
                <button
                  type="submit"
                  className="rounded-lg bg-[#4F8A5B] px-3.5 py-1.5 text-xs font-medium text-white hover:bg-[#3f724a]"
                >
                  {editandoId ? 'Guardar cambios' : 'Crear insumo'}
                </button>
              </div>
            </form>
          )}

          <div className="mb-4 flex flex-wrap gap-2">
            <div className="relative flex-1">
              <Search className="pointer-events-none absolute top-2 left-2.5 size-3.5 text-[#7A7A72]" />
              <input
                type="text"
                value={busqueda}
                onChange={(e) => setBusqueda(e.target.value)}
                placeholder="Buscar por código o descripción..."
                className="w-full rounded-xl border border-[#E7E3DA] py-1.5 pr-3 pl-8 text-xs"
              />
            </div>
            <select
              value={filtroCat}
              onChange={(e) => setFiltroCat(e.target.value as 'TODAS' | CategoriaInsumo)}
              className="rounded-xl border border-[#E7E3DA] bg-white px-2.5 py-1.5 text-xs"
            >
              <option value="TODAS">Todas las categorías</option>
              {CATEGORIAS.map((c) => (
                <option key={c} value={c}>
                  {c}
                </option>
              ))}
            </select>
          </div>

          <div className="space-y-2.5">
            {insumosFiltrados.length === 0 && (
              <p className="py-6 text-center text-xs text-[#7A7A72]">
                No hay insumos que coincidan con el filtro.
              </p>
            )}
            {insumosFiltrados.map((i) => {
              const critico = i.stockActual <= i.stockMinimo
              return (
                <div
                  key={i.id}
                  className="flex flex-wrap items-center justify-between gap-3 rounded-xl border border-[#E7E3DA] bg-[#FBF9F5] p-3 text-xs"
                >
                  <div className="min-w-0 flex-1">
                    <div className="flex flex-wrap items-center gap-1.5">
                      <span className="font-semibold text-[#293A32]">{i.codigo}</span>
                      <span className="rounded bg-white px-1.5 py-0.5 text-[10px] text-[#7A7A72]">
                        {i.categoria}
                      </span>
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
                      Mínimo: {i.stockMinimo} {i.unidad} · Costo: S/ {i.precioCosto.toFixed(2)}
                    </p>
                  </div>

                  <div className="flex items-center gap-1.5">
                    <button
                      type="button"
                      disabled={!puedeGestionar}
                      onClick={() => handleAjuste(i.id, -1)}
                      className="rounded-lg border border-[#E7E3DA] bg-white p-1.5 hover:bg-red-50 disabled:cursor-not-allowed disabled:opacity-45"
                      aria-label="Restar 1"
                    >
                      <Minus className="size-3.5" />
                    </button>
                    <span className="w-9 text-center text-sm font-bold text-[#293A32]">
                      {i.stockActual}
                    </span>
                    <button
                      type="button"
                      disabled={!puedeGestionar}
                      onClick={() => handleAjuste(i.id, 1)}
                      className="rounded-lg border border-[#E7E3DA] bg-white p-1.5 hover:bg-[#EEF5F0] disabled:cursor-not-allowed disabled:opacity-45"
                      aria-label="Sumar 1"
                    >
                      <Plus className="size-3.5" />
                    </button>
                    <button
                      type="button"
                      disabled={!puedeGestionar}
                      onClick={() => abrirEditar(i)}
                      className="ml-1 rounded-lg border border-[#E7E3DA] bg-white p-1.5 text-[#293A32] hover:bg-[#F3EEE6] disabled:cursor-not-allowed disabled:opacity-45"
                      title="Editar insumo"
                    >
                      <Pencil className="size-3.5" />
                    </button>
                    <button
                      type="button"
                      disabled={!puedeGestionar}
                      onClick={() => handleEliminarInsumo(i)}
                      className="rounded-lg border border-[#E7E3DA] bg-white p-1.5 text-red-600 hover:bg-red-50 disabled:cursor-not-allowed disabled:opacity-45"
                      title="Eliminar insumo"
                    >
                      <Trash2 className="size-3.5" />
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
              disabled={!puedeRetazos}
              className="w-full rounded-xl bg-[#293A32] px-3 py-2 text-xs font-medium text-white hover:bg-[#1f2c26] disabled:cursor-not-allowed disabled:opacity-45"
            >
              {puedeRetazos
                ? 'Clasificar y registrar retazo'
                : 'Solo Admin o Carpintero (RBAC)'}
            </button>
          </form>

          <div className="mt-4 space-y-2">
            {retazos.map((r) => (
              <div
                key={r.id}
                className="flex items-start justify-between gap-2 rounded-xl border border-[#E7E3DA] bg-[#FBF9F5] p-2.5 text-xs"
              >
                <div>
                  <div className="flex flex-wrap items-center gap-1.5">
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
                    {r.materialDescripcion}{' '}
                    {r.origenOrdenCodigo ? `· ${r.origenOrdenCodigo}` : ''}
                  </p>
                </div>
                {puedeGestionar && (
                  <button
                    type="button"
                    onClick={() => handleEliminarRetazo(r.id)}
                    className="rounded p-1 text-[#7A7A72] hover:bg-red-50 hover:text-red-600"
                    title="Eliminar retazo"
                  >
                    <Trash2 className="size-3.5" />
                  </button>
                )}
              </div>
            ))}
          </div>
        </section>
      </div>
    </div>
  )
}
