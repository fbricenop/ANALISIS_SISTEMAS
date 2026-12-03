import { useEffect, useState } from 'react'
import { cargarEstado } from '../data/store'

export function DashboardResumen() {
  const [kpi, setKpi] = useState({
    ingresos: 0,
    porCobrar: 0,
    pedidosActivos: 0,
    alertasStock: 0,
  })

  useEffect(() => {
    const sync = () => {
      const st = cargarEstado()
      const ingresos = st.pedidos.reduce((acc, p) => acc + p.montoPagado, 0)
      const porCobrar = st.pedidos.reduce((acc, p) => acc + p.saldoPendiente, 0)
      const pedidosActivos = st.pedidos.filter(
        (p) => p.estado !== 'ENTREGADO_LIQUIDADO' && p.estado !== 'CANCELADO'
      ).length
      const alertasStock = st.insumos.filter(
        (i) => i.stockActual <= i.stockMinimo
      ).length
      setKpi({ ingresos, porCobrar, pedidosActivos, alertasStock })
    }
    sync()
    window.addEventListener('koki:state-updated', sync)
    return () => window.removeEventListener('koki:state-updated', sync)
  }, [])

  return (
    <section className="mb-8 grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
      <div className="rounded-2xl border border-[#E7E3DA] bg-white p-4 shadow-sm">
        <p className="text-xs text-[#7A7A72]">Ingresos cobrados (RF-008)</p>
        <p className="mt-1 text-2xl font-bold text-[#4F8A5B]">
          S/ {kpi.ingresos.toFixed(2)}
        </p>
      </div>
      <div className="rounded-2xl border border-[#E7E3DA] bg-white p-4 shadow-sm">
        <p className="text-xs text-[#7A7A72]">Cuentas por cobrar (saldo 50%)</p>
        <p className="mt-1 text-2xl font-bold text-[#A37754]">
          S/ {kpi.porCobrar.toFixed(2)}
        </p>
      </div>
      <div className="rounded-2xl border border-[#E7E3DA] bg-white p-4 shadow-sm">
        <p className="text-xs text-[#7A7A72]">Pedidos en proceso</p>
        <p className="mt-1 text-2xl font-bold text-[#293A32]">{kpi.pedidosActivos}</p>
      </div>
      <div className="rounded-2xl border border-[#E7E3DA] bg-white p-4 shadow-sm">
        <p className="text-xs text-[#7A7A72]">Alertas de stock crítico</p>
        <p className="mt-1 text-2xl font-bold text-red-600">{kpi.alertasStock}</p>
      </div>
    </section>
  )
}
