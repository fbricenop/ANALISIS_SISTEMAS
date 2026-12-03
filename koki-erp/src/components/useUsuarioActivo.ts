import { useEffect, useState } from 'react'
import { USUARIOS_DEMO } from '../data/seed'
import { obtenerUsuarioActivo } from '../data/store'
import type { Usuario } from '../domain/types'

export function useUsuarioActivo(): Usuario {
  const [usuario, setUsuario] = useState<Usuario>(USUARIOS_DEMO[0])

  useEffect(() => {
    setUsuario(obtenerUsuarioActivo())
    const sync = () => setUsuario(obtenerUsuarioActivo())
    window.addEventListener('koki:user-updated', sync)
    return () => window.removeEventListener('koki:user-updated', sync)
  }, [])

  return usuario
}
