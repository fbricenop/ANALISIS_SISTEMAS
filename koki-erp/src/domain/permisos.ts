/**
 * Matriz de Control de Acceso Basado en Roles (RBAC — RNF-004)
 * Fuente: ESQUEMA_MAESTRO_KOKI.md
 */

import type { RolUsuario } from './types'

export type AccionRBAC =
  | 'COTIZAR'
  | 'COBRAR_CAJA'
  | 'OPERAR_TALLER'
  | 'OPERAR_DESPACHO'
  | 'GESTIONAR_INVENTARIO'
  | 'REGISTRAR_RETAZOS'

const MATRIZ_PERMISOS: Record<RolUsuario, AccionRBAC[]> = {
  ADMIN: [
    'COTIZAR',
    'COBRAR_CAJA',
    'OPERAR_TALLER',
    'OPERAR_DESPACHO',
    'GESTIONAR_INVENTARIO',
    'REGISTRAR_RETAZOS',
  ],
  VENDEDOR_CAJA: ['COTIZAR', 'COBRAR_CAJA'],
  CARPINTERO: ['OPERAR_TALLER', 'REGISTRAR_RETAZOS'],
  TRANSPORTISTA: ['OPERAR_DESPACHO'],
}

export const ETIQUETA_ROL: Record<RolUsuario, string> = {
  ADMIN: 'Dueño / Administrador',
  VENDEDOR_CAJA: 'Vendedor / Caja',
  CARPINTERO: 'Maestro Carpintero',
  TRANSPORTISTA: 'Transportista',
}

export function tienePermiso(rol: RolUsuario, accion: AccionRBAC): boolean {
  return MATRIZ_PERMISOS[rol]?.includes(accion) ?? false
}

export function mensajeSinPermiso(rol: RolUsuario, accion: AccionRBAC): string {
  return `RNF-004 (RBAC): El perfil "${ETIQUETA_ROL[rol]}" no tiene permiso para realizar esta acción (${accion}). Cambia de perfil en la barra superior para probar este módulo.`
}
