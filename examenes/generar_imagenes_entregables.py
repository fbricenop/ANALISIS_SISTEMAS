# -*- coding: utf-8 -*-
"""
Generador de 5 Infografías PNG (1600x920) — Carpeta `examenes/imagenes/`
Una imagen visual nítida y sin errores tipográficos por cada entregable (01 al 05).
"""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parent
IMG_DIR = ROOT / "imagenes"
TMP_HTML_DIR = IMG_DIR / "_tmp_html"

BASE_CSS = """
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body {
    width: 1600px; height: 920px; overflow: hidden;
    font-family: 'Segoe UI', Calibri, Arial, sans-serif;
    background: #FBF9F5; color: #292A27;
    display: flex; flex-direction: column;
  }
  .header {
    background: #293A32; color: #fff; padding: 26px 44px;
    border-bottom: 6px solid #A37754;
    display: flex; justify-content: space-between; align-items: center;
  }
  .header h1 { font-size: 30px; font-weight: 700; letter-spacing: -0.3px; }
  .header p { font-size: 15px; color: #D9B68F; margin-top: 4px; }
  .badge {
    background: #384E44; color: #D9B68F; padding: 8px 16px;
    border-radius: 999px; font-size: 13px; font-weight: 700;
    border: 1px solid #A37754;
  }
  .content { flex: 1; padding: 28px 44px; display: flex; flex-direction: column; gap: 20px; }
  .grid-2 { display: grid; grid-template-columns: 1fr 1fr; gap: 22px; flex: 1; }
  .card {
    background: #fff; border: 1.5px solid #E7E3DA; border-radius: 16px;
    padding: 20px 22px; box-shadow: 0 2px 8px rgba(41,58,50,0.05);
  }
  .card h2 {
    font-size: 17px; color: #293A32; margin-bottom: 12px;
    border-left: 4px solid #A37754; padding-left: 10px;
  }
  table { width: 100%; border-collapse: collapse; font-size: 13px; }
  th { background: #293A32; color: #fff; padding: 8px 10px; text-align: left; font-weight: 600; }
  td { padding: 7px 10px; border-bottom: 1px solid #E7E3DA; }
  tr:nth-child(even) td { background: #FBF9F5; }
  .pill { display: inline-block; padding: 2px 8px; border-radius: 999px; font-size: 11px; font-weight: 700; }
  .pill-green { background: #E4F3E8; color: #2F6E3E; }
  .pill-red { background: #FDE8E8; color: #B91C1C; }
  .pill-orange { background: #FEF3C7; color: #B45309; }
  .pill-dark { background: #293A32; color: #D9B68F; }
  .kpi-row { display: grid; grid-template-columns: repeat(4, 1fr); gap: 16px; }
  .kpi {
    background: #fff; border: 1.5px solid #E7E3DA; border-radius: 14px;
    padding: 16px 18px; border-top: 4px solid #293A32;
  }
  .kpi.wood { border-top-color: #A37754; }
  .kpi.sage { border-top-color: #4F8A5B; }
  .kpi .lbl { font-size: 12px; color: #7A7A72; font-weight: 600; text-transform: uppercase; }
  .kpi .val { font-size: 28px; font-weight: 800; color: #293A32; margin-top: 4px; }
  .kpi .sub { font-size: 12px; color: #7A7A72; margin-top: 2px; }
  pre {
    background: #1F2B25; color: #F4EFE6; padding: 14px 16px; border-radius: 12px;
    font-family: Consolas, monospace; font-size: 12.5px; line-height: 1.48; white-space: pre-wrap;
  }
  .kw { color: #D9B68F; font-weight: 700; }
  .str { color: #86EFAC; }
  .footer {
    padding: 10px 44px; background: #F3EEE6; border-top: 1px solid #E7E3DA;
    display: flex; justify-content: space-between; font-size: 12px; color: #66665E;
  }
"""


def wrap(title: str, subtitle: str, badge: str, body: str) -> str:
    return f"""<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"/><style>{BASE_CSS}</style></head>
<body>
  <div class="header">
    <div><h1>{title}</h1><p>{subtitle}</p></div>
    <span class="badge">{badge}</span>
  </div>
  <div class="content">{body}</div>
  <div class="footer">
    <span>Mueblería Koki — KOKI-ERP/MES · UNJBG ESIS (Análisis de Sistemas 2026-II)</span>
    <span>Estándares: ISO 29148 · ISO 25010 · IFPUG · ISO 16085 · BDD · SQA</span>
  </div>
</body></html>"""


PAGES: dict[str, str] = {
    "01_invest_bdd_koki": wrap(
        "01. Historias de Usuario (INVEST) y Criterios BDD (Gherkin)",
        "Product Backlog MVP (34 SP) · Requisitos Vivos Declarativos y Casos Borde",
        "ENTREGABLE 01 · INVEST + BDD",
        """
        <div class="grid-2">
          <div class="card">
            <h2>Matriz de Evaluación INVEST (HU-01 a HU-07)</h2>
            <table>
              <thead><tr><th>ID</th><th>Historia / Módulo</th><th>RF / RN</th><th>INVEST</th><th>SP</th></tr></thead>
              <tbody>
                <tr><td><b>HU-01</b></td><td>Solicitud con foto obligatoria</td><td>RF-01 / RN-01</td><td><span class="pill pill-green">6/6 ✓</span></td><td><b>5</b></td></tr>
                <tr><td><b>HU-02</b></td><td>Cotización humana + sugerida</td><td>RF-02 / RN-03</td><td><span class="pill pill-green">6/6 ✓</span></td><td><b>3</b></td></tr>
                <tr><td><b>HU-03</b></td><td>Conversión Pedido + OT + UUID</td><td>RF-03 / RN-02</td><td><span class="pill pill-green">6/6 ✓</span></td><td><b>8</b></td></tr>
                <tr><td><b>HU-04</b></td><td>Inventario CRUD + Semáforo</td><td>RF-04 / RN-04</td><td><span class="pill pill-green">6/6 ✓</span></td><td><b>5</b></td></tr>
                <tr><td><b>HU-05</b></td><td>Monitoreo de Caja Diaria</td><td>RF-05 / RN-05..08</td><td><span class="pill pill-green">6/6 ✓</span></td><td><b>5</b></td></tr>
                <tr><td><b>HU-06</b></td><td>Tablero Kanban de Taller</td><td>RF-06 / RN-07</td><td><span class="pill pill-green">6/6 ✓</span></td><td><b>5</b></td></tr>
                <tr><td><b>HU-07</b></td><td>Portal Público de Rastreo</td><td>RF-07</td><td><span class="pill pill-green">6/6 ✓</span></td><td><b>3</b></td></tr>
              </tbody>
            </table>
            <div style="margin-top:16px;padding:12px 14px;background:#FBF9F5;border-radius:10px;border:1px solid #E7E3DA;font-size:13px;">
              <b>Enunciado Modelo (HU-01):</b> "<b>Como</b> vendedor de tienda, <b>quiero</b> registrar una solicitud con tipo de mueble, color e imagen obligatoria, <b>para</b> que el cotizador disponga de información completa en &le; 1.5 s."
            </div>
          </div>
          <div class="card">
            <h2>Requisitos Vivos BDD (Gherkin Declarativo + Scenario Outline)</h2>
            <pre><span class="kw">Feature:</span> Conversión de Solicitud a Pedido y Orden (RF-03 / RN-02)

<span class="kw">Scenario:</span> Conversión exitosa de solicitud COTIZADA
  <span class="kw">Given</span> solicitud <span class="str">"SOL-2026-014"</span> en estado <span class="str">"COTIZADA"</span> por S/ 1,250
  <span class="kw">When</span> el vendedor confirma conversión con adelanto S/ 625 vía Yape
  <span class="kw">Then</span> crea Pedido + código UUID + Orden <span class="str">"EN_ESPERA"</span> en &le; 1.5 s

<span class="kw">Scenario Outline:</span> Bloqueo en estados no permitidos (RN-02)
  <span class="kw">Given</span> solicitud <span class="str">"&lt;codigo&gt;"</span> en estado <span class="str">"&lt;estado&gt;"</span>
  <span class="kw">When</span> intenta convertir a pedido y orden de taller
  <span class="kw">Then</span> bloquea transacción y muestra <span class="str">"&lt;error&gt;"</span>

  <span class="kw">Examples:</span>
  | codigo       | estado      | error                                   |
  | SOL-2026-001 | PENDIENTE   | Aún no ha sido cotizada por cotizador   |
  | SOL-2026-004 | RECHAZADA   | No se puede enviar solicitud rechazada  |
  | SOL-2026-009 | EN_CONTRATO | Ya fue convertida previamente en pedido |</pre>
          </div>
        </div>
        """,
    ),
    "02_flujo_agil_7_pasos": wrap(
        "02. Flujo de Trabajo Ágil en 7 Pasos (RUP + Scrum)",
        "Ciclo operativo desde la necesidad cruda (N-001..N-007) hasta el Pull Request aprobado bajo DoD",
        "ENTREGABLE 02 · FLUJO ÁGIL 7 PASOS",
        """
        <div style="display:grid;grid-template-columns:repeat(4,1fr);gap:18px;margin-top:8px;">
          <div class="card" style="border-top:5px solid #293A32;">
            <span class="pill pill-dark">PASO 1</span>
            <h2 style="margin-top:10px;border:none;padding:0;">Product Backlog</h2>
            <p style="font-size:13.5px;line-height:1.5;color:#444;">Captura de necesidades <b>N-001..N-007</b>, formalización ISO 29148 y priorización MoSCoW de <b>HU-01..HU-07 (34 SP)</b>.</p>
          </div>
          <div class="card" style="border-top:5px solid #A37754;">
            <span class="pill pill-orange">PASO 2</span>
            <h2 style="margin-top:10px;border:none;padding:0;">Refinamiento – INVEST</h2>
            <p style="font-size:13.5px;line-height:1.5;color:#444;">Revisión de <b>I-N-V-E-S-T</b>, negociación de alcance, estimación Fibonacci y verificación de puerta <b>DoR</b>.</p>
          </div>
          <div class="card" style="border-top:5px solid #4F8A5B;">
            <span class="pill pill-green">PASO 3</span>
            <h2 style="margin-top:10px;border:none;padding:0;">Criterios BDD</h2>
            <p style="font-size:13.5px;line-height:1.5;color:#444;">Redacción de escenarios <b>Given–When–Then</b> y tablas <i>Scenario Outline</i> antes de codificar (estilo declarativo).</p>
          </div>
          <div class="card" style="border-top:5px solid #293A32;">
            <span class="pill pill-dark">PASO 4</span>
            <h2 style="margin-top:10px;border:none;padding:0;">GitHub Issues</h2>
            <p style="font-size:13.5px;line-height:1.5;color:#444;">Registro de HU con criterios BDD y desglose en tareas técnicas: <b>TK-Frontend</b>, <b>TK-Backend</b> y <b>TK-DB</b>.</p>
          </div>
        </div>
        <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:22px;margin-top:4px;">
          <div class="card" style="border-top:5px solid #A37754;">
            <span class="pill pill-orange">PASO 5</span>
            <h2 style="margin-top:10px;border:none;padding:0;">Sprint Backlog (Kanban)</h2>
            <p style="font-size:13.5px;line-height:1.5;color:#444;">Selección para Sprints semanales (28 días / 4 Sprints) y flujo en tablero: <b>To Do &rarr; In Progress &rarr; Review &rarr; QA &rarr; Done</b>.</p>
          </div>
          <div class="card" style="border-top:5px solid #4F8A5B;">
            <span class="pill pill-green">PASO 6</span>
            <h2 style="margin-top:10px;border:none;padding:0;">Desarrollo y Testing</h2>
            <p style="font-size:13.5px;line-height:1.5;color:#444;">Implementación en <b>Astro + React + Tailwind + TS</b> y ejecución de pruebas funcionales contra escenarios BDD (&le; 1.5 s).</p>
          </div>
          <div class="card" style="border-top:5px solid #293A32;">
            <span class="pill pill-dark">PASO 7</span>
            <h2 style="margin-top:10px;border:none;padding:0;">Pull Request y DoD</h2>
            <p style="font-size:13.5px;line-height:1.5;color:#444;">Revisión por pares (<i>Peer Review</i>), integración a <code>develop</code>, build limpio (<code>0</code> errores) y cumplimiento 100% de <b>DoD</b>.</p>
          </div>
        </div>
        <div class="card" style="background:#293A32;color:#fff;padding:16px 24px;display:flex;justify-content:space-between;align-items:center;">
          <div style="font-size:14px;"><b style="color:#D9B68F;">Puertas de Calidad Activas:</b> &nbsp; DoR (Entrada al Sprint) &nbsp;&bull;&nbsp; Peer Review (Pull Request) &nbsp;&bull;&nbsp; DoD (Salida verificada)</div>
          <span class="pill pill-green">4 Sprints Semanales = 28 Días</span>
        </div>
        """,
    ),
    "03_costeo_ifpug_p50_p80": wrap(
        "03. Costeo y Estimación Técnica (IFPUG / PERT / Monte Carlo)",
        "Productividad: 8 h/UFP · Tarifa: S/ 40.00/h · Conciliación P50 vs. P80 sin doble contabilización",
        "ENTREGABLE 03 · COSTEO P50 / P80",
        """
        <div class="kpi-row">
          <div class="kpi"><div class="lbl">Tamaño Funcional IFPUG</div><div class="val">84 UFP</div><div class="sub">6 EI · 2 EO · 2 EQ · 5 ILF · 1 EIF</div></div>
          <div class="kpi wood"><div class="lbl">Base Nominal (P50)</div><div class="val">672 h</div><div class="sub">S/ 26,880.00 (50% confianza)</div></div>
          <div class="kpi"><div class="lbl">Media PERT (O/M/P)</div><div class="val">694.3 h</div><div class="sub">O: 571 · M: 672 · P: 907 h</div></div>
          <div class="kpi sage"><div class="lbl">Compromiso Total (P80)</div><div class="val">S/ 32,400</div><div class="sub">810 h (672 + 54 mit. + 84 res.)</div></div>
        </div>
        <div class="card" style="flex:1;">
          <h2>Matriz de Costeo por Historia de Usuario Seleccionada (P50 vs. Compromiso P80)</h2>
          <table>
            <thead>
              <tr><th>ID HU</th><th>Módulo Funcional</th><th>UFP</th><th>P50 (h)</th><th>Costo P50</th><th>Mitigación (ER&ge;12)</th><th>Reserva P80</th><th>Total P80 (h)</th><th>Costo P80 (S/)</th></tr>
            </thead>
            <tbody>
              <tr><td><b>HU-01</b></td><td>Registro Solicitud con Foto (RF-01)</td><td>16</td><td>128 h</td><td>S/ 5,120</td><td>+16 h (RT-01)</td><td>+16 h</td><td><b>160 h</b></td><td><b>S/ 6,400.00</b></td></tr>
              <tr><td><b>HU-02</b></td><td>Cotización Humana/Sugerida (RF-02)</td><td>4</td><td>32 h</td><td>S/ 1,280</td><td>+20 h (RT-03, RG-01)</td><td>+4 h</td><td><b>56 h</b></td><td><b>S/ 2,240.00</b></td></tr>
              <tr><td><b>HU-03</b></td><td>Conversión Pedido + OT + UUID (RF-03)</td><td>27</td><td>216 h</td><td>S/ 8,640</td><td>+0 h</td><td>+27 h</td><td><b>243 h</b></td><td><b>S/ 9,720.00</b></td></tr>
              <tr><td><b>HU-04</b></td><td>Inventario CRUD + Semáforo (RF-04)</td><td>13</td><td>104 h</td><td>S/ 4,160</td><td>+8 h (RT-02)</td><td>+13 h</td><td><b>125 h</b></td><td><b>S/ 5,000.00</b></td></tr>
              <tr><td><b>HU-05</b></td><td>Monitoreo de Caja Diaria (RF-05)</td><td>16</td><td>128 h</td><td>S/ 5,120</td><td>+0 h</td><td>+16 h</td><td><b>144 h</b></td><td><b>S/ 5,760.00</b></td></tr>
              <tr><td><b>HU-06</b></td><td>Tablero Kanban de Taller (RF-06)</td><td>4</td><td>32 h</td><td>S/ 1,280</td><td>+10 h (RE-01)</td><td>+4 h</td><td><b>46 h</b></td><td><b>S/ 1,840.00</b></td></tr>
              <tr><td><b>HU-07</b></td><td>Portal Público de Rastreo (RF-07)</td><td>4</td><td>32 h</td><td>S/ 1,280</td><td>+0 h</td><td>+4 h</td><td><b>36 h</b></td><td><b>S/ 1,440.00</b></td></tr>
              <tr style="background:#293A32;color:#fff;font-weight:700;">
                <td style="background:#293A32;color:#D9B68F;">TOTAL</td><td style="background:#293A32;color:#fff;">7 Historias (34 SP) — Sin Doble Conteo</td>
                <td style="background:#293A32;color:#fff;">84</td><td style="background:#293A32;color:#fff;">672 h</td><td style="background:#293A32;color:#fff;">S/ 26,880</td>
                <td style="background:#293A32;color:#D9B68F;">+54 h</td><td style="background:#293A32;color:#D9B68F;">+84 h</td>
                <td style="background:#293A32;color:#86EFAC;">810 h</td><td style="background:#293A32;color:#86EFAC;">S/ 32,400.00</td>
              </tr>
            </tbody>
          </table>
        </div>
        """,
    ),
    "04_matriz_riesgos_iso16085": wrap(
        "04. Matriz de Gestión de Riesgos y Tratamiento (ISO/IEC/IEEE 16085:2021)",
        "12 riesgos evaluados en Matriz 5x5 · Umbral obligatorio ER >= 12 · Conciliación sin doble conteo",
        "ENTREGABLE 04 · ISO 16085",
        """
        <div class="card">
          <h2>Riesgos Críticos y Altos con Tratamiento Obligatorio (Umbral ER = P &times; I &ge; 12)</h2>
          <table>
            <thead>
              <tr><th>ID</th><th>Cat.</th><th>Riesgo</th><th>ER</th><th>Mitigación Proactiva</th><th>Contingencia Reactiva</th><th>Trigger</th><th>Hrs</th></tr>
            </thead>
            <tbody>
              <tr><td><b>RT-01</b></td><td>Téc.</td><td>Fallo subida fotos móvil</td><td><span class="pill pill-red">16</span></td><td>Compresión cliente &le; 2 MB</td><td>Caché IndexedDB + reintento</td><td>HTTP 5xx &gt; 2%</td><td><b>16h</b></td></tr>
              <tr><td><b>RG-03</b></td><td>Gest.</td><td>Scope Creep (SUNAT real)</td><td><span class="pill pill-red">16</span></td><td>Puerta DoR + CCB Trueque</td><td>Congelar Sprint y pasar a v2</td><td>Pedido fuera WBS</td><td><b>CCB</b></td></tr>
              <tr><td><b>RT-03</b></td><td>Téc.</td><td>Precios en cero / negativos</td><td><span class="pill pill-orange">15</span></td><td>Validación Decimal + BDD</td><td>Bloquear pedido + alerta dueño</td><td>Precio &le; 0</td><td><b>10h</b></td></tr>
              <tr><td><b>RT-02</b></td><td>Téc.</td><td>Consultas SQL sin índices</td><td><span class="pill pill-orange">12</span></td><td>Índices compuestos insumos</td><td>Caché lectura temporal</td><td>P95 &gt; 1.5 s</td><td><b>8h</b></td></tr>
              <tr><td><b>RG-01</b></td><td>Gest.</td><td>Demora calibración fórmula</td><td><span class="pill pill-orange">12</span></td><td>2 talleres + % editables</td><td>Usar 10% merma / 30% margen</td><td>Día 7 sin firma</td><td><b>10h</b></td></tr>
              <tr><td><b>RE-01</b></td><td>Ext.</td><td>Internet inestable en taller</td><td><span class="pill pill-orange">12</span></td><td>Modo offline-first localStorage</td><td>Respaldo local + sync posterior</td><td>&gt; 3 cortes/día</td><td><b>10h</b></td></tr>
            </tbody>
          </table>
        </div>
        <div class="grid-2">
          <div class="card">
            <h2>Riesgos Monitoreados (ER &lt; 12)</h2>
            <p style="font-size:13.5px;line-height:1.65;">
              &bull; <b>RT-04 (ER=10):</b> Falta RBAC en MVP &rarr; <i>Resuelto con permisos.ts</i><br/>
              &bull; <b>RG-02 (ER=9):</b> Desvío vistas Kanban &rarr; Revisión semanal<br/>
              &bull; <b>RG-04 (ER=9):</b> Bloqueos FE/BE &rarr; Daily Scrum 15 min<br/>
              &bull; <b>RE-04 (ER=9):</b> Alza melamina &rarr; Validez cotización 15 días<br/>
              &bull; <b>RE-03 (ER=8):</b> Corte luz Tacna &rarr; UPS / respaldo móvil<br/>
              &bull; <b>RE-02 (ER=4):</b> Fotos catálogo inicial &rarr; Aceptar y monitorear
            </p>
          </div>
          <div class="card" style="background:#293A32;color:#fff;">
            <h2 style="color:#D9B68F;border-left-color:#D9B68F;">Matriz de Conciliación (Cero Doble Conteo)</h2>
            <div style="font-size:14.5px;line-height:1.85;margin-top:8px;">
              <div>1. Esfuerzo Base WBS (P50): <b style="float:right;">672 h &nbsp;(S/ 26,880)</b></div>
              <div>2. Mitigaciones Proactivas (ER &ge; 12): <b style="float:right;color:#D9B68F;">+ 54 h &nbsp;(S/ 2,160)</b></div>
              <div>3. Reserva Probabilística Monte Carlo: <b style="float:right;color:#D9B68F;">+ 84 h &nbsp;(S/ 3,360)</b></div>
              <div style="border-top:1px solid #4F685C;margin-top:8px;padding-top:8px;font-size:17px;">
                <b>COMPROMISO TOTAL P80:</b> <b style="float:right;color:#86EFAC;">810 h &nbsp;(S/ 32,400)</b>
              </div>
            </div>
          </div>
        </div>
        """,
    ),
    "05_rtm_18_eslabones_sqa": wrap(
        "05. Trazabilidad RTM de 18 Eslabones y Auditoría SQA",
        "Cobertura Bidireccional 100% (6 Fases) · Bitácora H-01..H-08 Cerrada · Quality Gate Sign-Off",
        "ENTREGABLE 05 · RTM + SQA",
        """
        <div class="card">
          <h2>Cadena End-to-End de 18 Eslabones (6 Fases Verificadas al 100%)</h2>
          <div style="display:grid;grid-template-columns:repeat(6,1fr);gap:10px;margin-top:8px;">
            <div style="background:#FBF9F5;border:1.5px solid #293A32;border-radius:10px;padding:10px;font-size:12px;">
              <b style="color:#293A32;">1. ANÁLISIS</b><br/>1. NEC (N-001..07)<br/>2. RF / RNF<br/>3. RN-01..08<br/>4. DFD 1.0/2.0<br/>5. CU (UCD)
            </div>
            <div style="background:#FBF9F5;border:1.5px solid #A37754;border-radius:10px;padding:10px;font-size:12px;">
              <b style="color:#A37754;">2. DISEÑO</b><br/>6. MA (Análisis)<br/>7. DIS (Diseño TS / BD / UI)
            </div>
            <div style="background:#FBF9F5;border:1.5px solid #4F8A5B;border-radius:10px;padding:10px;font-size:12px;">
              <b style="color:#4F8A5B;">3. ÁGIL</b><br/>8. HU (INVEST)<br/>9. S (Sprint 1..4)<br/>10. TK (Issues)
            </div>
            <div style="background:#FBF9F5;border:1.5px solid #293A32;border-radius:10px;padding:10px;font-size:12px;">
              <b style="color:#293A32;">4. DEVOPS</b><br/>11. BR/C (Git)<br/>12. PR (Review)<br/>13. COMP<br/>14. B (Build)
            </div>
            <div style="background:#FBF9F5;border:1.5px solid #A37754;border-radius:10px;padding:10px;font-size:12px;">
              <b style="color:#A37754;">5. QA (V&amp;V)</b><br/>15. CP (Pruebas)<br/>16. EV (Evidencia QA)
            </div>
            <div style="background:#E4F3E8;border:1.5px solid #4F8A5B;border-radius:10px;padding:10px;font-size:12px;">
              <b style="color:#2F6E3E;">6. CIERRE</b><br/>17. REL + ENV/D<br/>18. AC (Sign-Off)
            </div>
          </div>
        </div>
        <div class="grid-2">
          <div class="card">
            <h2>Bitácora SQA de Hallazgos (H-01 a H-08 — 8/8 Cerrados)</h2>
            <table>
              <thead><tr><th>Obs.</th><th>Tax.</th><th>Defecto Corregido</th><th>Estado</th></tr></thead>
              <tbody>
                <tr><td><b>OBS-01</b></td><td>H-04</td><td>Validación estado COTIZADA en Proc. 3.1</td><td><span class="pill pill-green">Cerrado</span></td></tr>
                <tr><td><b>OBS-02</b></td><td>H-02</td><td>Eliminado Gold Plating (WhatsApp)</td><td><span class="pill pill-green">Cerrado</span></td></tr>
                <tr><td><b>OBS-03</b></td><td>H-01</td><td>Cerrados campos "?" en Ficha del Caso</td><td><span class="pill pill-green">Cerrado</span></td></tr>
                <tr><td><b>OBS-04</b></td><td>H-08</td><td>RNF-01 cuantificado (&le; 1.5s / 300 usr)</td><td><span class="pill pill-green">Cerrado</span></td></tr>
                <tr><td><b>OBS-05/06</b></td><td>H-06/07</td><td>Gherkin declarativo + Decimal(10,2)</td><td><span class="pill pill-green">Cerrado</span></td></tr>
                <tr><td><b>OBS-07/08</b></td><td>H-05/03</td><td>Conciliación P50/P80 + enlaces RTM Caja</td><td><span class="pill pill-green">Cerrado</span></td></tr>
              </tbody>
            </table>
          </div>
          <div class="card" style="background:#293A32;color:#fff;display:flex;flex-direction:column;justify-content:center;gap:14px;">
            <span class="pill pill-green" style="align-self:flex-start;font-size:13px;padding:6px 14px;">DICTAMEN SQA: APROBADO (SIGN-OFF)</span>
            <h2 style="color:#D9B68F;border:none;padding:0;font-size:22px;margin:0;">Quality Gate de Cierre Superado</h2>
            <div style="font-size:15px;line-height:1.8;">
              &bull; <b>Cobertura RTM:</b> 100.0% (25/25 elementos trazados)<br/>
              &bull; <b>Defectos Críticos / Altos Abiertos:</b> 0 (8/8 resueltos)<br/>
              &bull; <b>Volatilidad de Requisitos:</b> 3.2% (umbral &lt; 10%)<br/>
              &bull; <b>Build MVP koki-erp:</b> 7 páginas compiladas, 0 errores
            </div>
          </div>
        </div>
        """,
    ),
}


def main() -> None:
    IMG_DIR.mkdir(parents=True, exist_ok=True)
    TMP_HTML_DIR.mkdir(parents=True, exist_ok=True)
    for name, content in PAGES.items():
        (TMP_HTML_DIR / f"{name}.html").write_text(content, encoding="utf-8")
    print(f"HTMLs de infografías generados: {len(PAGES)} en {TMP_HTML_DIR}")


if __name__ == "__main__":
    main()
