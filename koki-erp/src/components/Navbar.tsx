import { Lock, RotateCcw } from 'lucide-react'
import { USUARIOS_DEMO } from '../data/seed'
import { cambiarUsuarioActivo, reiniciarDatosDemo } from '../data/store'
import { tienePermiso, type AccionRBAC } from '../domain/permisos'
import { useUsuarioActivo } from './useUsuarioActivo'

const LINKS: { href: string; label: string; accion?: AccionRBAC }[] = [
  { href: '/', label: 'Inicio' },
  { href: '/cotizador', label: 'Cotizador', accion: 'COTIZAR' },
  { href: '/caja', label: 'Caja 50%', accion: 'COBRAR_CAJA' },
  { href: '/taller', label: 'Taller', accion: 'OPERAR_TALLER' },
  { href: '/despacho', label: 'Despacho', accion: 'OPERAR_DESPACHO' },
  { href: '/inventario', label: 'Almacén', accion: 'GESTIONAR_INVENTARIO' },
  { href: '/rastreo', label: 'Rastreo' },
]

export function Navbar({ currentPath }: { currentPath: string }) {
  const usuario = useUsuarioActivo()

  function handleRoleChange(e: React.ChangeEvent<HTMLSelectElement>) {
    cambiarUsuarioActivo(e.target.value)
  }

  function handleReset() {
    if (window.confirm('¿Restaurar los datos demo iniciales en localStorage?')) {
      reiniciarDatosDemo()
      window.location.reload()
    }
  }

  return (
    <header className="sticky top-0 z-30 border-b border-[#E7E3DA] bg-white/95 backdrop-blur">
      <div className="mx-auto flex max-w-6xl flex-wrap items-center justify-between gap-3 px-4 py-3">
        <a href="/" className="flex items-center gap-2.5">
          <span className="flex size-8 items-center justify-center rounded-lg bg-[#293A32] text-xs font-bold text-[#D9B68F]">
            MK
          </span>
          <div className="leading-tight">
            <span className="block text-sm font-semibold text-[#293A32]">
              KOKI-ERP
            </span>
            <span className="block text-[10px] text-[#7A7A72]">
              RBAC · localStorage
            </span>
          </div>
        </a>

        <nav className="flex flex-wrap items-center gap-1">
          {LINKS.map((item) => {
            const active =
              item.href === '/'
                ? currentPath === '/'
                : currentPath.startsWith(item.href)
            const permitido = !item.accion || tienePermiso(usuario.rol, item.accion)
            return (
              <a
                key={item.href}
                href={item.href}
                title={
                  permitido
                    ? item.label
                    : `${item.label} (solo lectura para ${usuario.rol})`
                }
                className={`inline-flex items-center gap-1 rounded-lg px-2.5 py-1.5 text-xs font-medium transition ${
                  active
                    ? 'bg-[#293A32] text-white'
                    : permitido
                      ? 'text-[#292A27] hover:bg-[#F3EEE6]'
                      : 'text-[#9A9A92] hover:bg-[#F3EEE6]'
                }`}
              >
                {item.label}
                {!permitido && <Lock className="size-3 opacity-70" />}
              </a>
            )
          })}
        </nav>

        <div className="flex items-center gap-2">
          <select
            aria-label="Perfil activo"
            value={usuario.id}
            onChange={handleRoleChange}
            className="rounded-lg border border-[#E7E3DA] bg-[#FBF9F5] px-2.5 py-1.5 text-xs font-medium text-[#293A32]"
          >
            {USUARIOS_DEMO.map((u) => (
              <option key={u.id} value={u.id}>
                {u.nombre}
              </option>
            ))}
          </select>
          <button
            type="button"
            onClick={handleReset}
            title="Restaurar datos demo"
            className="inline-flex items-center gap-1 rounded-lg border border-[#E7E3DA] bg-white px-2 py-1.5 text-xs text-[#7A7A72] hover:border-[#A37754] hover:text-[#293A32]"
          >
            <RotateCcw className="size-3.5" />
            <span className="hidden sm:inline">Demo</span>
          </button>
        </div>
      </div>
    </header>
  )
}
