# -*- coding: utf-8 -*-
"""
Generador de Presentación PowerPoint (.pptx) — KOKI-ERP/MES (Mueblería Koki)
----------------------------------------------------------------------------
Crea `entregbles/SALIDA_INFORME/EXPOSICION_FINAL_KOKI.pptx` (12 diapositivas 16:9)
usando únicamente librería estándar de Python (sin pip install).
Alineado a `09_GUION_EXPOSICION_4_PERSONAS.md` y a la Rúbrica de Evaluación (C1–C20).
"""

from __future__ import annotations

import html
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SALIDA_PPTX = ROOT / "entregbles" / "SALIDA_INFORME" / "EXPOSICION_FINAL_KOKI.pptx"

# Dimensiones 16:9 en EMUs (13.333 in x 7.5 in)
SLIDE_W = 12192000
SLIDE_H = 6858000


def esc(text: str) -> str:
    return html.escape(text, quote=True)


def shape_rect(
    sp_id: int,
    name: str,
    x: int,
    y: int,
    cx: int,
    cy: int,
    fill_hex: str,
    text: str = "",
    font_size_pt: int = 18,
    color_hex: str = "FFFFFF",
    bold: bool = False,
    align: str = "l",
) -> str:
    tx_body = ""
    if text:
        b_attr = ' b="1"' if bold else ""
        tx_body = f"""
        <p:txBody>
          <a:bodyPr wrap="square" lIns="120000" tIns="60000" rIns="120000" bIns="60000" anchor="ctr"/>
          <a:lstStyle/>
          <a:p>
            <a:pPr algn="{align}"/>
            <a:r>
              <a:rPr lang="es-PE" sz="{font_size_pt * 100}"{b_attr} dirty="0">
                <a:solidFill><a:srgbClr val="{color_hex}"/></a:solidFill>
                <a:latin typeface="Calibri"/>
              </a:rPr>
              <a:t>{esc(text)}</a:t>
            </a:r>
          </a:p>
        </p:txBody>"""
    else:
        tx_body = "<p:txBody><a:bodyPr/><a:lstStyle/><a:p/></p:txBody>"

    return f"""
      <p:sp>
        <p:nvSpPr>
          <p:cNvPr id="{sp_id}" name="{esc(name)}"/>
          <p:cNvSpPr/>
          <p:nvPr/>
        </p:nvSpPr>
        <p:spPr>
          <a:xfrm><a:off x="{x}" y="{y}"/><a:ext cx="{cx}" cy="{cy}"/></a:xfrm>
          <a:prstGeom prst="rect"><a:avLst/></a:prstGeom>
          <a:solidFill><a:srgbClr val="{fill_hex}"/></a:solidFill>
          <a:ln><a:noFill/></a:ln>
        </p:spPr>{tx_body}
      </p:sp>"""


def shape_bullets(
    sp_id: int,
    name: str,
    x: int,
    y: int,
    cx: int,
    cy: int,
    bullets: list[str],
    font_size_pt: int = 18,
    color_hex: str = "292A27",
) -> str:
    paras = []
    for item in bullets:
        if ":" in item and not item.startswith("http"):
            head, rest = item.split(":", 1)
            runs = (
                f'<a:r><a:rPr lang="es-PE" sz="{font_size_pt * 100}" b="1" dirty="0">'
                f'<a:solidFill><a:srgbClr val="293A32"/></a:solidFill><a:latin typeface="Calibri"/>'
                f"</a:rPr><a:t>• {esc(head)}:</a:t></a:r>"
                f'<a:r><a:rPr lang="es-PE" sz="{font_size_pt * 100}" dirty="0">'
                f'<a:solidFill><a:srgbClr val="{color_hex}"/></a:solidFill><a:latin typeface="Calibri"/>'
                f"</a:rPr><a:t>{esc(rest)}</a:t></a:r>"
            )
        else:
            runs = (
                f'<a:r><a:rPr lang="es-PE" sz="{font_size_pt * 100}" dirty="0">'
                f'<a:solidFill><a:srgbClr val="{color_hex}"/></a:solidFill><a:latin typeface="Calibri"/>'
                f"</a:rPr><a:t>• {esc(item)}</a:t></a:r>"
            )
        paras.append(
            f'<a:p><a:pPr marL="180000" indent="-180000"><a:spcAft><a:spcPts val="1000"/></a:spcAft></a:pPr>{runs}</a:p>'
        )

    return f"""
      <p:sp>
        <p:nvSpPr>
          <p:cNvPr id="{sp_id}" name="{esc(name)}"/>
          <p:cNvSpPr txBox="1"/>
          <p:nvPr/>
        </p:nvSpPr>
        <p:spPr>
          <a:xfrm><a:off x="{x}" y="{y}"/><a:ext cx="{cx}" cy="{cy}"/></a:xfrm>
          <a:prstGeom prst="rect"><a:avLst/></a:prstGeom>
          <a:noFill/>
        </p:spPr>
        <p:txBody>
          <a:bodyPr wrap="square" lIns="60000" tIns="60000" rIns="60000" bIns="60000"/>
          <a:lstStyle/>
          {''.join(paras)}
        </p:txBody>
      </p:sp>"""


def shape_table(
    sp_id: int,
    name: str,
    x: int,
    y: int,
    cx: int,
    cy: int,
    rows: list[list[str]],
    font_size_pt: int = 13,
) -> str:
    ncols = len(rows[0])
    col_w = cx // ncols
    grid_cols = "".join(f'<a:gridCol w="{col_w}"/>' for _ in range(ncols))
    row_h = max(360000, cy // len(rows))

    tr_xml = []
    for r_idx, row in enumerate(rows):
        is_hdr = r_idx == 0
        fill = "293A32" if is_hdr else ("FFFFFF" if r_idx % 2 == 1 else "F3EEE6")
        txt_color = "FFFFFF" if is_hdr else "292A27"
        b_attr = ' b="1"' if is_hdr else ""
        tcs = []
        for cell in row:
            tcs.append(f"""
              <a:tc>
                <a:txBody>
                  <a:bodyPr anchor="ctr" lIns="70000" rIns="70000" tIns="40000" bIns="40000"/>
                  <a:lstStyle/>
                  <a:p>
                    <a:r>
                      <a:rPr lang="es-PE" sz="{font_size_pt * 100}"{b_attr} dirty="0">
                        <a:solidFill><a:srgbClr val="{txt_color}"/></a:solidFill>
                        <a:latin typeface="Calibri"/>
                      </a:rPr>
                      <a:t>{esc(cell)}</a:t>
                    </a:r>
                  </a:p>
                </a:txBody>
                <a:tcPr>
                  <a:solidFill><a:srgbClr val="{fill}"/></a:solidFill>
                </a:tcPr>
              </a:tc>""")
        tr_xml.append(f'<a:tr h="{row_h}">{"".join(tcs)}</a:tr>')

    return f"""
      <p:graphicFrame>
        <p:nvGraphicFramePr>
          <p:cNvPr id="{sp_id}" name="{esc(name)}"/>
          <p:cNvGraphicFramePr><a:graphicFrameLocks noGrp="1"/></p:cNvGraphicFramePr>
          <p:nvPr/>
        </p:nvGraphicFramePr>
        <p:xfrm><a:off x="{x}" y="{y}"/><a:ext cx="{cx}" cy="{cy}"/></p:xfrm>
        <a:graphic>
          <a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/table">
            <a:tbl>
              <a:tblPr firstRow="1" bandRow="1"/>
              <a:tblGrid>{grid_cols}</a:tblGrid>
              {"".join(tr_xml)}
            </a:tbl>
          </a:graphicData>
        </a:graphic>
      </p:graphicFrame>"""


def build_slide_xml(slide: dict, idx: int, total: int) -> str:
    shapes = []
    if slide.get("cover"):
        # Portada elegante fondo verde bosque
        shapes.append(shape_rect(2, "Bg", 0, 0, SLIDE_W, SLIDE_H, "293A32"))
        shapes.append(shape_rect(3, "Accent", 0, 5600000, SLIDE_W, 120000, "A37754"))
        shapes.append(
            shape_rect(
                4,
                "Badge",
                900000,
                1100000,
                5200000,
                480000,
                "384E44",
                "UNJBG · ESIS · ANÁLISIS DE SISTEMAS (2026-II)",
                font_size_pt=13,
                color_hex="D9B68F",
                bold=True,
            )
        )
        shapes.append(
            shape_rect(
                5,
                "Title",
                900000,
                1850000,
                10400000,
                1500000,
                "293A32",
                slide["title"],
                font_size_pt=40,
                color_hex="FFFFFF",
                bold=True,
            )
        )
        shapes.append(
            shape_rect(
                6,
                "Subtitle",
                900000,
                3450000,
                10400000,
                950000,
                "293A32",
                slide["subtitle"],
                font_size_pt=20,
                color_hex="D9B68F",
            )
        )
        shapes.append(
            shape_rect(
                7,
                "Team",
                900000,
                5900000,
                10400000,
                550000,
                "293A32",
                slide["footer"],
                font_size_pt=14,
                color_hex="E7E3DA",
            )
        )
    else:
        # Diapositiva estándar fondo crema + barra superior verde bosque
        shapes.append(shape_rect(2, "Bg", 0, 0, SLIDE_W, SLIDE_H, "FBF9F5"))
        shapes.append(shape_rect(3, "Header", 0, 0, SLIDE_W, 1050000, "293A32"))
        shapes.append(shape_rect(4, "HeaderBar", 0, 1050000, SLIDE_W, 65000, "A37754"))
        shapes.append(
            shape_rect(
                5,
                "Title",
                550000,
                140000,
                9200000,
                520000,
                "293A32",
                slide["title"],
                font_size_pt=26,
                color_hex="FFFFFF",
                bold=True,
            )
        )
        shapes.append(
            shape_rect(
                6,
                "Tag",
                9800000,
                260000,
                2000000,
                420000,
                "384E44",
                slide.get("tag", ""),
                font_size_pt=12,
                color_hex="D9B68F",
                bold=True,
                align="ctr",
            )
        )
        shapes.append(
            shape_rect(
                7,
                "Sub",
                550000,
                640000,
                11000000,
                340000,
                "293A32",
                slide.get("subtitle", ""),
                font_size_pt=13,
                color_hex="D9B68F",
            )
        )

        next_id = 10
        top_y = 1320000
        if slide.get("bullets"):
            h_bullets = 2100000 if slide.get("table") else 4600000
            shapes.append(
                shape_bullets(
                    next_id,
                    "Bullets",
                    550000,
                    top_y,
                    11100000,
                    h_bullets,
                    slide["bullets"],
                    font_size_pt=16 if slide.get("table") else 19,
                )
            )
            next_id += 1
            top_y += h_bullets + 140000

        if slide.get("table"):
            h_tbl = max(2000000, 6150000 - top_y)
            shapes.append(
                shape_table(
                    next_id,
                    "Table",
                    550000,
                    top_y,
                    11100000,
                    h_tbl,
                    slide["table"],
                    font_size_pt=13,
                )
            )
            next_id += 1

        # Pie de página con expositor y número de lámina
        shapes.append(shape_rect(next_id, "FooterLine", 550000, 6350000, 11100000, 18000, "E7E3DA"))
        shapes.append(
            shape_rect(
                next_id + 1,
                "FooterText",
                550000,
                6390000,
                9000000,
                360000,
                "FBF9F5",
                slide.get("footer", "KOKI-ERP/MES · Mueblería Koki"),
                font_size_pt=11,
                color_hex="7A7A72",
            )
        )
        shapes.append(
            shape_rect(
                next_id + 2,
                "PageNum",
                10400000,
                6390000,
                1250000,
                360000,
                "FBF9F5",
                f"{idx} / {total}",
                font_size_pt=11,
                color_hex="293A32",
                bold=True,
                align="r",
            )
        )

    return f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<p:sld xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"
       xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"
       xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">
  <p:cSld>
    <p:spTree>
      <p:nvGrpSpPr>
        <p:cNvPr id="1" name=""/>
        <p:cNvGrpSpPr/>
        <p:nvPr/>
      </p:nvGrpSpPr>
      <p:grpSpPr>
        <a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm>
      </p:grpSpPr>
      {''.join(shapes)}
    </p:spTree>
  </p:cSld>
  <p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr>
</p:sld>"""


SLIDES: list[dict] = [
    {
        "cover": True,
        "title": "KOKI-ERP/MES — Mueblería Koki",
        "subtitle": "Expediente Integral de Planificación, Estimación, Gobernanza, Auditoría ISO/IEC 29110 y MVP Funcional",
        "footer": "Equipo (4 Integrantes): Integrante 1 (PM) · Integrante 2 (BA) · Integrante 3 (DEV-1) · Integrante 4 (QA)",
    },
    {
        "title": "1. Problema, Alcance y Reglas de Negocio",
        "subtitle": "Evidencias verificables del diagnóstico en Mueblería Koki (Tacna, Perú)",
        "tag": "C1 · C5",
        "bullets": [
            "Problemática (E-01): Cuadernos físicos, cotizaciones lentas/inconsistentes, despieces ambiguos y llamadas constantes de clientes.",
            "Alcance (In Scope): 8 RF (ISO 29148), 7 RNF cuantificados (ISO 25010) y 5 Reglas de Negocio (RN-KOK-01..05).",
            "Fuera de alcance: CNC automático, geolocalización satelital y pasarelas internacionales.",
        ],
        "table": [
            ["Regla", "Política Organizacional Aplicada en el Software"],
            ["RN-KOK-01", "Cotización paramétrica: Planchas*(1+%Merma) + Herrajes + Adicionales + M.Obra × (1+%Margen)"],
            ["RN-KOK-02", "Anticipo obligatorio ≥ 50% para habilitar Orden de Trabajo en taller"],
            ["RN-KOK-03", "Retazo > 0.50m × 0.50m = RETAZO_REAPROVECHABLE; menor = MERMA_DESECHO"],
            ["RN-KOK-04 / 05", "Validación DNI/RUC SUNAT y bloqueo de entrega si queda saldo pendiente > 0"],
        ],
        "footer": "Integrante 1 (PM) · Min 00:00 – 01:00",
    },
    {
        "title": "2. Ciclo de Vida del Proyecto (RUP + Scrum)",
        "subtitle": "Justificado por alcance transversal (5 áreas), complejidad de RN-KOK y mitigación temprana de riesgos",
        "tag": "Criterio 6",
        "bullets": [
            "Por qué RUP iterativo: Estabiliza arquitectura y dominio antes de programar, evitando retrabajo de Cascada.",
            "Distribución alineada a teoría RUP: 14.3% Incepción · 19.6% Elaboración · 55.1% Construcción · 11.0% Transición.",
        ],
        "table": [
            ["Fase RUP", "Paquetes WBS", "Esfuerzo (E)", "Hito", "Entregable Principal"],
            ["1. Incepción", "PT-01, PT-02", "26.66 h (14%)", "LCO", "SRS ISO 29148 + Reglas RN-KOK"],
            ["2. Elaboración", "PT-03, PT-04", "36.66 h (20%)", "LCA", "UML/DFD + RTM + IFPUG/PERT/Riesgos"],
            ["3. Construcción", "PT-05 a PT-10", "103.00 h (55%)", "IOC", "MVP koki-erp (RBAC + CRUD + RN-KOK)"],
            ["4. Transición", "PT-11, PT-12", "20.66 h (11%)", "PR", "Gobernanza SCM + Auditoría ISO 29110"],
        ],
        "footer": "Integrante 1 (PM) · Min 01:00 – 02:30",
    },
    {
        "title": "3. Estructura de Desglose del Trabajo (EDT / WBS)",
        "subtitle": "12 Paquetes de Trabajo verificables con responsable único e hitos de línea base",
        "tag": "Criterio 7",
        "table": [
            ["ID", "Paquete de Trabajo", "Responsable", "Hito / LB"],
            ["PT-01 / 02", "Elicitación, Alcance, SRS (RF/RNF) y Reglas RN-KOK", "Integrante 2 (BA)", "H1 (LB-01)"],
            ["PT-03 / 04", "Modelado DFD/UML, Arquitectura, RTM, PF, PERT y Riesgos", "Int. 3 / Int. 1", "H2 (LB-02)"],
            ["PT-05 / 06", "Base TS + Motor RN-KOK + Cotizador (RF-001) + Caja 50% (RF-002)", "Integrante 3 (DEV-1)", "H3 (Sprint 1)"],
            ["PT-07 / 08", "Taller/Despiece (RF-003/04) + Despacho (RF-005) + Rastreo (RF-006)", "Int. 3 / Int. 4", "H4 (Sprint 2)"],
            ["PT-09 / 10", "Almacén CRUD + Retazos (RF-007) + RBAC (RNF-004) + QA Build", "Int. 4 / Int. 1", "H5 (LB-03)"],
            ["PT-11 / 12", "Gobernanza SCM + Auditoría ISO/IEC 29110 + Demo y Sustentación", "Int. 4 / Int. 1", "H6 (LB-04)"],
        ],
        "footer": "Integrante 1 (PM) · Min 02:30 – 04:00",
    },
    {
        "title": "4. Estimación por Puntos de Función (IFPUG)",
        "subtitle": "Conteo sobre el subconjunto priorizado RF-001..RF-008 (26 funciones identificadas)",
        "tag": "Criterio 8",
        "bullets": [
            "Factor de Ajuste (14 GSC): TDI = 42 → VAF = 0.65 + (0.01 × 42) = 1.07.",
            "Puntos de Función Ajustados (AFP): 119 UFP × 1.07 = 127.33 PF.",
            "Esfuerzo estimado (productividad 1.45 h/PF en Astro+React+TS): 184.63 horas-persona.",
        ],
        "table": [
            ["Componente IFPUG", "Cantidad", "UFP", "% Peso", "Ejemplo en KOKI-ERP"],
            ["ILF (Datos Internos)", "6", "42", "35.3%", "Cotizaciones, Pedidos, Pagos, OT, Insumos"],
            ["EIF (Interfaz Externa)", "1", "5", "4.2%", "Servicio Validación Fiscal SUNAT/OSE"],
            ["EI (Entradas Externas)", "9", "31", "26.1%", "Anticipo 50% (Alta=6), CRUD Insumos"],
            ["EO (Salidas Derivadas)", "6", "29", "24.4%", "Cálculo RN-KOK-01, Ficha Despiece, KPIs"],
            ["EQ (Consultas Externas)", "4", "12", "10.1%", "Rastreo público RF-006, Kanban Taller"],
            ["TOTAL UFP / AFP", "26", "119 UFP", "100%", "AFP = 127.33 PF → 184.63 h"],
        ],
        "footer": "Integrante 2 (BA) · Min 04:00 – 05:15",
    },
    {
        "title": "5. Estimación de Tres Puntos (PERT)",
        "subtitle": "Cálculo de E = (O + 4M + P)/6 y σ = (P - O)/6 para los 12 paquetes de la EDT",
        "tag": "Criterio 9",
        "bullets": [
            "Totales PERT: O = 134 h · M = 182 h · P = 260 h → Esperado E = 187.00 h · σ = 6.26 h.",
            "Intervalo de confianza 95% (E ± 2σ): 174.48 h a 199.52 h (~4 semanas a 48 h-equipo/sem).",
            "Triangulación validada: IFPUG (184.63 h) vs. PERT (187.00 h) → desviación de solo 1.27%.",
        ],
        "table": [
            ["Paquetes con Mayor Incertidumbre", "O (h)", "M (h)", "P (h)", "E (h)", "σ² (h²)"],
            ["PT-06: Cotizador + Caja 50% (3 reglas RN)", "16", "22", "32", "22.67", "7.11"],
            ["PT-03: Modelado DFD y UML completo", "16", "22", "30", "22.33", "5.44"],
            ["PT-07: Taller + Ficha de Despiece", "14", "18", "26", "18.67", "4.00"],
            ["PT-09: Almacén CRUD + Retazos", "12", "16", "24", "16.67", "4.00"],
            ["TOTAL PROYECTO (12 paquetes)", "134", "182", "260", "187.00", "39.22 (σ=6.26)"],
        ],
        "footer": "Integrante 2 (BA) · Min 05:15 – 06:20",
    },
    {
        "title": "6. Gestión de Riesgos y Ajuste de Escenarios",
        "subtitle": "Integración de estimaciones PERT + Reserva EMV (+26.50 h) = Plan Aprobado 213.50 h",
        "tag": "Criterio 10",
        "bullets": [
            "Reserva de contingencia (Σ EMV): +26.50 h (~14.2%) → Cronograma maestro de 5 semanas (240 h capacidad).",
            "Escenario pesimista ajustado (Top-3 riesgos = +40 h): 227 h (absorbible dentro de las 5 semanas).",
            "Mitigación ejecutada (R-02): Desacople con localStorage + mock SUNAT eliminó fallos de red en demo.",
        ],
        "table": [
            ["ID", "Riesgo Crítico", "Prob.", "Impacto", "EMV", "Mitigación Aplicada"],
            ["R-02", "Fallo BD nube / SUNAT en demo", "0.50", "16 h", "8.00 h", "localStorage + seed + CDR mock"],
            ["R-01", "Cambio en fórmula de cotización", "0.40", "12 h", "4.80 h", "Función pura aislada en reglasNegocio.ts"],
            ["R-06", "Indisponibilidad de 1 integrante", "0.35", "12 h", "4.20 h", "Módulos independientes + buffer S5"],
            ["R-05", "Conflictos por commits en main", "0.45", "8 h", "3.60 h", "Política SCM, .gitignore y tags LB-XX"],
            ["R-03/04", "Desbalanceo UML / conflictos RBAC", "0.35/0.30", "10/8 h", "5.90 h", "Matriz RTM + permisos.ts centralizado"],
        ],
        "footer": "Integrante 2 (BA) · Min 06:20 – 07:15",
    },
    {
        "title": "7. Cronograma y Backlog Refinement",
        "subtitle": "Priorización MoSCoW, puertas DoR/DoD y 2 sesiones formales de refinamiento",
        "tag": "Criterio 11",
        "bullets": [
            "Refinement #1 (Fin S2): Se dividió HU-02 (Caja) moviendo OSE real a v2 y adoptando localStorage para mitigar R-02.",
            "Refinement #2 (Fin S3): Se elevó RBAC real (HU-07) y CRUD completo de Almacén (HU-06) a prioridad Must.",
        ],
        "table": [
            ["Sprint / Sem", "Historias Entregadas", "Reglas / Requisitos", "Estado"],
            ["Sem 1–2", "Análisis, SRS, UML, IFPUG, PERT, Riesgos", "RF-001..008, RNF-001..007", "Hecho (LB-01/02)"],
            ["Sprint 1 (S3)", "HU-01 Cotizador · HU-02 Caja 50%", "RF-001, RF-002, RN-KOK-01/02/04", "Hecho"],
            ["Sprint 2 (S4)", "HU-03 Taller/Despiece · HU-04 Despacho · HU-05 Rastreo", "RF-003..006, RN-KOK-05", "Hecho"],
            ["Sprint 3 (S4)", "HU-06 Almacén CRUD · HU-07 RBAC · HU-08 Dashboard", "RF-007, RF-008, RN-KOK-03, RNF-004", "Hecho (LB-03)"],
            ["Sem 5", "Auditoría ISO 29110, SCM y Sustentación", "PM.1–PM.4, SI.1–SI.6", "Hecho (LB-04)"],
        ],
        "footer": "Integrante 2 (BA) · Min 07:15 – 08:00",
    },
    {
        "title": "8. Demostración en Vivo del MVP (koki-erp/)",
        "subtitle": "Evidencia verificable en navegador: http://localhost:4321 (Astro + React + TS + localStorage)",
        "tag": "DEMO EN VIVO",
        "bullets": [
            "1. /cotizador (RF-001): Cálculo en tiempo real con RN-KOK-01 y anticipo mínimo 50%.",
            "2. /caja (RF-002): Prueba negativa con anticipo < 50% (bloqueo RN-KOK-02) → cobro válido + OT + código rastreo.",
            "3. /taller (RF-003/004): Avance en tablero ME-01 y Ficha Técnica de Despiece editable e imprimible.",
            "4. /despacho (RF-005): Bloqueo de entrega con saldo pendiente (RN-KOK-05) → cobro contra entrega → entregado.",
            "5. /inventario (RF-007): CRUD completo, alertas de stock crítico y clasificación de retazos RN-KOK-03.",
            "6. RBAC (RNF-004) + /rastreo (RF-006): Cambio de rol a Transportista (candados) y consulta pública KOKI-2026.",
        ],
        "footer": "Integrante 3 (DEV-1) · Min 08:00 – 12:00 (Demo directa en navegador)",
    },
    {
        "title": "9. Gobernanza de Configuración (SCM)",
        "subtitle": "Repositorio fbricenop/ANALISIS_SISTEMAS, líneas base verificables y roles",
        "tag": "Criterio 12",
        "bullets": [
            "Elementos controlados: ESQUEMAS/, DIAGRAMAS_DE_CLASE/, koki-erp/src/ y entregbles/ (.gitignore aísla node_modules y molde).",
            "Estándar formalizado: Ramas feat/*, fix/*, docs/* + Conventional Commits + SemVer + Pull Request con peer review.",
        ],
        "table": [
            ["Línea Base", "Versión", "Alcance Congelado", "Commit Real Verificable"],
            ["LB-01", "v0.1.0", "SRS, Necesidades, Reglas RN-KOK y Esquema Maestro", "efe0736"],
            ["LB-02", "v0.5.0", "Diagramas UML/DFD (RF-01..07, Clases, Despliegue)", "2cae5a9"],
            ["LB-03", "v0.9.0", "MVP koki-erp con localStorage, RBAC y CRUD Almacén", "4ca9cd4"],
            ["LB-04", "v1.0.0", "Expediente Final, Auditoría ISO 29110 y Consolidado", "Commit de cierre"],
        ],
        "footer": "Integrante 4 (QA) · Min 12:00 – 13:15",
    },
    {
        "title": "10. Auditoría ISO/IEC 29110 y Pensamiento Crítico",
        "subtitle": "Autoevaluación honesta del Perfil Básico VSE: 18/20 puntos (90.0% cumplimiento)",
        "tag": "C13 · C18",
        "bullets": [
            "Proceso PM (Gestión de Proyectos): 7/8 (87.5%) — PM.1, PM.2 y PM.4 cumplen; brecha real en PM.3.",
            "Proceso SI (Implementación de Software): 11/12 (91.7%) — SI.1..SI.4 y SI.6 cumplen; brecha real en SI.5.",
        ],
        "table": [
            ["ID", "Brecha Real Detectada (Autocrítica)", "Acción Correctiva (Plan de Mejora)"],
            ["MC-01", "PM.3: Commits tempranos directos a main con mensajes informales (funciona!, huh)", "Protección de main, ramas feat/*, Conventional Commits y tags LB-XX"],
            ["MC-02", "SI.5: Faltan tests unitarios automatizados (RNF-007 pide ≥ 70% cobertura)", "Suite node:test / Vitest para casos RTM CP-COT-01..CP-DSP-01"],
            ["MC-03", "Persistencia localStorage limitada a un navegador en el MVP", "Reemplazar store.ts por API REST + PostgreSQL en v2 sin tocar dominio"],
        ],
        "footer": "Integrante 4 (QA) · Min 13:15 – 14:45",
    },
    {
        "title": "11. Conclusiones y Cierre",
        "subtitle": "Resultados fundamentados y alineados con los objetivos de Mueblería Koki",
        "tag": "Criterio 3",
        "bullets": [
            "Trazabilidad integral 100%: Desde entrevistas en Mueblería Koki (E-01) hasta código ejecutable en koki-erp/ verificando RN-KOK-01..05 y RBAC.",
            "Rigor cuantitativo demostrado: Convergencia entre IFPUG (184.63 h) y PERT (187.00 h) con reserva de riesgos EMV (+26.50 h) en 5 semanas.",
            "Calidad y mejora continua: Cumplimiento del 90% frente al Perfil Básico ISO/IEC 29110 con brechas reconocidas y plan correctivo verificable.",
            "Arquitectura lista para escalar: El desacople en capas permite migrar a PostgreSQL y OSE SUNAT en v2 sin reescribir la lógica de negocio.",
        ],
        "footer": "Integrante 4 (QA) · Min 14:45 – 16:00 · ¡Gracias por su atención!",
    },
]


def build_pptx(output_path: Path) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    total = len(SLIDES)

    slide_overrides = "\n".join(
        f'  <Override PartName="/ppt/slides/slide{i}.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slide+xml"/>'
        for i in range(1, total + 1)
    )
    content_types = f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
  <Default Extension="xml" ContentType="application/xml"/>
  <Override PartName="/ppt/presentation.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.presentation.main+xml"/>
  <Override PartName="/ppt/slideMasters/slideMaster1.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slideMaster+xml"/>
  <Override PartName="/ppt/slideLayouts/slideLayout1.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slideLayout+xml"/>
  <Override PartName="/ppt/theme/theme1.xml" ContentType="application/vnd.openxmlformats-officedocument.theme+xml"/>
{slide_overrides}
</Types>"""

    root_rels = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="ppt/presentation.xml"/>
</Relationships>"""

    sld_ids = "\n".join(
        f'    <p:sldId id="{255 + i}" r:id="rId{i + 1}"/>'
        for i in range(1, total + 1)
    )
    presentation_xml = f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<p:presentation xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"
                xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"
                xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">
  <p:sldMasterIdLst><p:sldMasterId id="2147483648" r:id="rId1"/></p:sldMasterIdLst>
  <p:sldIdLst>
{sld_ids}
  </p:sldIdLst>
  <p:sldSz cx="{SLIDE_W}" cy="{SLIDE_H}"/>
  <p:notesSz cx="{SLIDE_H}" cy="{SLIDE_W}"/>
</p:presentation>"""

    pres_rels_items = [
        '  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideMaster" Target="slideMasters/slideMaster1.xml"/>'
    ] + [
        f'  <Relationship Id="rId{i + 1}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slide" Target="slides/slide{i}.xml"/>'
        for i in range(1, total + 1)
    ]
    presentation_rels = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">\n'
        + "\n".join(pres_rels_items)
        + "\n</Relationships>"
    )

    slide_master_xml = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<p:sldMaster xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"
             xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"
             xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">
  <p:cSld><p:spTree><p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr><p:grpSpPr/></p:spTree></p:cSld>
  <p:clrMap bg1="lt1" tx1="dk1" bg2="lt2" tx2="dk2" accent1="accent1" accent2="accent2" accent3="accent3" accent4="accent4" accent5="accent5" accent6="accent6" hlink="hlink" folHlink="folHlink"/>
  <p:sldLayoutIdLst><p:sldLayoutId id="2147483649" r:id="rId1"/></p:sldLayoutIdLst>
</p:sldMaster>"""

    slide_master_rels = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideLayout" Target="../slideLayouts/slideLayout1.xml"/>
  <Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/theme" Target="../theme/theme1.xml"/>
</Relationships>"""

    slide_layout_xml = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<p:sldLayout xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"
             xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"
             xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" type="blank">
  <p:cSld><p:spTree><p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr><p:grpSpPr/></p:spTree></p:cSld>
  <p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr>
</p:sldLayout>"""

    slide_layout_rels = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideMaster" Target="../slideMasters/slideMaster1.xml"/>
</Relationships>"""

    slide_rels = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideLayout" Target="../slideLayouts/slideLayout1.xml"/>
</Relationships>"""

    theme_xml = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<a:theme xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" name="KokiTheme">
  <a:themeElements>
    <a:clrScheme name="Koki">
      <a:dk1><a:srgbClr val="292A27"/></a:dk1>
      <a:lt1><a:srgbClr val="FBF9F5"/></a:lt1>
      <a:dk2><a:srgbClr val="293A32"/></a:dk2>
      <a:lt2><a:srgbClr val="E7E3DA"/></a:lt2>
      <a:accent1><a:srgbClr val="293A32"/></a:accent1>
      <a:accent2><a:srgbClr val="A37754"/></a:accent2>
      <a:accent3><a:srgbClr val="4F8A5B"/></a:accent3>
      <a:accent4><a:srgbClr val="D9B68F"/></a:accent4>
      <a:accent5><a:srgbClr val="7A7A72"/></a:accent5>
      <a:accent6><a:srgbClr val="384E44"/></a:accent6>
      <a:hlink><a:srgbClr val="4F8A5B"/></a:hlink>
      <a:folHlink><a:srgbClr val="A37754"/></a:folHlink>
    </a:clrScheme>
    <a:fontScheme name="KokiFont">
      <a:majorFont><a:latin typeface="Calibri"/><a:ea typeface=""/><a:cs typeface=""/></a:majorFont>
      <a:minorFont><a:latin typeface="Calibri"/><a:ea typeface=""/><a:cs typeface=""/></a:minorFont>
    </a:fontScheme>
    <a:fmtScheme name="KokiFmt">
      <a:fillStyleLst><a:solidFill><a:schemeClr val="phClr"/></a:solidFill><a:solidFill><a:schemeClr val="phClr"/></a:solidFill><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:fillStyleLst>
      <a:lnStyleLst><a:ln w="9525"><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:ln><a:ln w="9525"><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:ln><a:ln w="9525"><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:ln></a:lnStyleLst>
      <a:effectStyleLst><a:effectStyle><a:effectLst/></a:effectStyle><a:effectStyle><a:effectLst/></a:effectStyle><a:effectStyle><a:effectLst/></a:effectStyle></a:effectStyleLst>
      <a:bgFillStyleLst><a:solidFill><a:schemeClr val="phClr"/></a:solidFill><a:solidFill><a:schemeClr val="phClr"/></a:solidFill><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:bgFillStyleLst>
    </a:fmtScheme>
  </a:themeElements>
</a:theme>"""

    with zipfile.ZipFile(output_path, "w", compression=zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", content_types)
        z.writestr("_rels/.rels", root_rels)
        z.writestr("ppt/presentation.xml", presentation_xml)
        z.writestr("ppt/_rels/presentation.xml.rels", presentation_rels)
        z.writestr("ppt/slideMasters/slideMaster1.xml", slide_master_xml)
        z.writestr("ppt/slideMasters/_rels/slideMaster1.xml.rels", slide_master_rels)
        z.writestr("ppt/slideLayouts/slideLayout1.xml", slide_layout_xml)
        z.writestr("ppt/slideLayouts/_rels/slideLayout1.xml.rels", slide_layout_rels)
        z.writestr("ppt/theme/theme1.xml", theme_xml)

        for idx, slide in enumerate(SLIDES, 1):
            z.writestr(f"ppt/slides/slide{idx}.xml", build_slide_xml(slide, idx, total))
            z.writestr(f"ppt/slides/_rels/slide{idx}.xml.rels", slide_rels)


if __name__ == "__main__":
    build_pptx(SALIDA_PPTX)
    print(f"PPTX generado correctamente ({len(SLIDES)} diapositivas): {SALIDA_PPTX}")
