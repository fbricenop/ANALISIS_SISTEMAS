import { ShieldAlert } from 'lucide-react'
import { mensajeSinPermiso, type AccionRBAC } from '../domain/permisos'
import type { RolUsuario } from '../domain/types'

export function BannerRBAC({
  rol,
  accion,
}: {
  rol: RolUsuario
  accion: AccionRBAC
}) {
  return (
    <div className="mb-5 flex items-start gap-2.5 rounded-2xl border border-amber-300 bg-amber-50 px-4 py-3 text-xs text-amber-900">
      <ShieldAlert className="mt-0.5 size-4 shrink-0 text-amber-700" />
      <div>
        <strong className="block font-semibold">Modo solo lectura — Control de Acceso RBAC</strong>
        <span>{mensajeSinPermiso(rol, accion)}</span>
      </div>
    </div>
  )
}
