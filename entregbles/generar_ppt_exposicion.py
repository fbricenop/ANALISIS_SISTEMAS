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
        "subtitle": "Del Diagnóstico al MVP Funcional: Análisis, Modelado, Planificación Cuantitativa, Riesgos ISO 16085, Auditoría ISO/IEC 29110 y Solución Web",
        "footer": "UNJBG · ESIS · Equipo (4 Integrantes): Integrante 1 (PM) · Integrante 2 (BA) · Integrante 3 (DEV-1) · Integrante 4 (QA)",
    },
    {
        "title": "1. Problema Real, Alcance y Acuerdos del Equipo",
        "subtitle": "Diagnóstico de campo en Mueblería Koki (Tacna) y organización del equipo (4 integrantes)",
        "tag": "C1 · C5",
        "bullets": [
            "Problemática (E-01): Cuadernos físicos propensos a pérdida, cotizaciones lentas por WhatsApp, bosquejos ambiguos en taller y llamadas constantes de clientes.",
            "Alcance MVP: Solicitudes/Cotizador, Caja diaria y anticipo, Inventario con semáforo, Taller Kanban/Despiece, Despacho y Portal Público de Rastreo.",
            "Fuera de alcance: Rastreo GPS satelital, facturación SUNAT en vivo, app nativa y CNC automático.",
        ],
        "table": [
            ["Integrante", "Rol en el Proyecto", "Entregables y Responsabilidad Principal"],
            ["Integrante 1", "Líder de Proyecto (PM) & SCM", "Ciclo de vida RUP, acuerdos, ramas/commits y líneas base LB-01..04"],
            ["Integrante 2", "Analista de Negocio (BA / PO)", "Elicitación, SRS ISO 29148, Backlog INVEST/BDD, WBS, IFPUG y PERT"],
            ["Integrante 3", "Arquitecto UML & Dev Core", "DFD/UML 2.5.1, solución MVP koki-erp (Cotizador, Caja, Taller, RBAC)"],
            ["Integrante 4", "Dev Frontend, QA & Auditor", "Despacho, Rastreo, Inventario CRUD, Riesgos ISO 16085 y Auditoría ISO 29110"],
        ],
        "footer": "Integrante 1 (PM) · Min 00:00 – 00:50",
    },
    {
        "title": "2. Ciclo de Vida Híbrido: RUP + Scrum (28 Días)",
        "subtitle": "Gobierno formal de ingeniería (RUP) + cadencia de entregas semanales (4 Sprints Scrum)",
        "tag": "Criterio 6",
        "bullets": [
            "Por qué RUP + Scrum: RUP garantiza arquitectura estable, SRS y trazabilidad; Scrum valida incrementos cada semana y mitiga riesgos temprano.",
        ],
        "table": [
            ["Fase RUP", "Iteración Scrum", "Enfoque de Ingeniería y Entregables Verificables"],
            ["1. Inicio", "Sprint 0 (Días 1–3)", "Visión, Ficha del Caso, Stakeholders (ST-001..007), Working Agreement y entorno"],
            ["2. Elaboración", "Sprint 1 (Días 4–10)", "Elicitación (N-001..007), SRS ISO 29148, RNF ISO 25010, DFD 0.0–1 y UML 2.5.1"],
            ["3. Construcción", "Sprints 2–3 (Días 11–24)", "Backlog INVEST, BDD Gherkin, WBS 100%, IFPUG, PERT y desarrollo MVP koki-erp"],
            ["4. Transición", "Sprint 4 (Días 25–28)", "Pruebas UAT, Riesgos ISO 16085, Auditoría SQA/ISO 29110, SCM y Quality Gate"],
        ],
        "footer": "Integrante 1 (PM) · Min 00:50 – 01:55",
    },
    {
        "title": "3. Elicitación, Requisitos (ISO 29148) y Calidad (ISO 25010)",
        "subtitle": "Transformación trazable: 7 Stakeholders → 7 Necesidades → 7 RU → 8 Reglas RN → 7 RF + 4 RNF",
        "tag": "Sec. 3 Informe",
        "bullets": [
            "Requisitos Funcionales (ISO 29148): RF-01 Solicitud c/imagen · RF-02 Cotizar · RF-03 Pedido+OT+UUID · RF-04 Inventario+Semáforo · RF-05 Caja · RF-06 Taller Kanban · RF-07 Rastreo.",
            "Requisitos No Funcionales (ISO 25010): RNF-01 ≤ 1.5s a 300 usuarios · RNF-02 Seguridad RBAC + hash · RNF-03 Responsive móvil · RNF-04 API REST JSON/TLS 1.3.",
        ],
        "table": [
            ["Regla", "Política de Negocio Verificable en el Sistema"],
            ["RN-01 / RN-03", "Imagen referencial obligatoria; precio final fijado por cotizador humano (cálculo = sugerido)"],
            ["RN-02 / RN-07", "Solo solicitudes COTIZADAS pasan a taller; flujo lineal EN_ESPERA → CORTE → ARMADO → TERMINADO"],
            ["RN-04", "Semáforo dinámico: ROJO (stock ≤ min), AMARILLO (≤ 1.5×min), VERDE (resto)"],
            ["RN-05/06/08", "Caja INGRESO/EGRESO > 0; Boleta/Factura/Simple; Efectivo, Yape, Plin, Transferencia, Tarjeta"],
        ],
        "footer": "Integrante 1 (PM) · Min 01:55 – 03:00",
    },
    {
        "title": "4. Modelado Multiparadigma: DFD y OMG UML 2.5.1",
        "subtitle": "Perspectiva de procesos balanceada (DFD) + arquitectura orientada a objetos (UML completo en págs. 10–34)",
        "tag": "Sec. 4–5",
        "bullets": [
            "DFD Nivel 0.0 (Contexto): Proceso 0.0 interactuando con Cliente, Empleado, Cotizador y Carpintero.",
            "DFD Nivel 0 y Nivel 1: 6 procesos core, 5 almacenes (D1..D5) y descomposición 3.1..3.4 cumpliendo la Regla de Balanceo.",
            "UML Estructural: Clases de Dominio (tipos Decimal estrictos), Despliegue en capas y Paquetes (UI / Servicios / Datos).",
            "UML Comportamiento: Diagramas de Casos de Uso (UCD), Actividades y Secuencia para cada RF-01 a RF-07.",
        ],
        "footer": "Integrante 1 (PM) · Min 03:00 – 04:00",
    },
    {
        "title": "5. Agile INVEST, BDD Gherkin y Backlog Refinement",
        "subtitle": "Requisitos vivos ejecutables + 2 sesiones formales de refinamiento con puertas DoR y DoD",
        "tag": "Criterio 11",
        "bullets": [
            "Product Backlog INVEST (34 SP): HU-01 a HU-07 trazadas 1 a 1 con RF-01..RF-07 + escenarios BDD Gherkin (Given-When-Then y Scenario Outline de rechazo).",
            "Puertas DoR / DoD: Ninguna historia entra sin criterios de aceptación ni cierra sin build limpio, reglas validadas y commit.",
        ],
        "table": [
            ["Sesión", "Momento", "Decisiones Trazables del Backlog Refinement"],
            ["Refinement #1", "Fin Elaboración", "Separar OSE SUNAT real a v2; adoptar localStorage + seed en MVP para mitigar riesgo de red en taller/demo"],
            ["Refinement #2", "Mitad Construcción", "Elevar RBAC real por rol (RNF-02) y CRUD completo de Inventario + Despiece editable a prioridad Must"],
        ],
        "footer": "Integrante 2 (BA) · Min 04:00 – 05:00",
    },
    {
        "title": "6. Línea Base WBS 100% y Puntos de Función (IFPUG)",
        "subtitle": "Desglose completo en 7 módulos (1.1..1.7) y medición funcional estandarizada (84 UFP)",
        "tag": "C7 · C8",
        "bullets": [
            "WBS / EDT 100%: 7 módulos verificables (Solicitudes, Cotización, Pedidos/OT, Inventario, Caja, Taller Kanban y Rastreo).",
            "Conteo IFPUG sustentado: 16 componentes funcionales (6 EI, 2 EO, 2 EQ, 5 ILF, 1 EIF) = 84 UFP.",
        ],
        "table": [
            ["Tipo IFPUG", "Cantidad", "Componentes Clave", "Subtotal PF"],
            ["EI (Entradas)", "6", "Solicitudes, Cotizar, Convertir Pedido (Alta=6), CRUD Insumo, Caja, Taller", "25 UFP"],
            ["EO (Salidas)", "2", "Resumen Diario de Caja (5) y Emitir Orden de Producción Taller (Alta=7)", "12 UFP"],
            ["EQ (Consultas)", "2", "Inventario con Semáforo (3) y Consulta Pública por UUID (4)", "7 UFP"],
            ["ILF (Datos Int.)", "5", "Solicitud, Pedido, OrdenProducción, Insumo, MovimientoCaja (7 c/u)", "35 UFP"],
            ["EIF (Externo)", "1", "Servicio Externo de Almacenamiento Storage", "5 UFP"],
            ["TOTAL", "16", "Tamaño Funcional Total del Sistema (SWMU Koki)", "84 UFP"],
        ],
        "footer": "Integrante 2 (BA) · Min 05:00 – 06:00",
    },
    {
        "title": "7. Estimación PERT, Monte Carlo (P50 / P80) y Presupuesto",
        "subtitle": "Conversión a esfuerzo probabilístico y presupuesto económico defendible",
        "tag": "Criterio 9",
        "bullets": [
            "Productividad base: 8 horas-persona/UFP → Esfuerzo Base Nominal P50 = 84 × 8 = 672 horas-persona.",
            "Estimación de 3 puntos PERT: Optimista O = 571 h · Más Probable M = 672 h · Pesimista P = 907 h → Media PERT = 694.3 h.",
            "Distribución por fases: Análisis 15% (100.8 h) · Diseño 15% (100.8 h) · Construcción 45% (302.4 h) · QA/SQA 25% (168.0 h).",
        ],
        "table": [
            ["Escenario / Percentil", "Esfuerzo Total", "Tarifa / Hora", "Presupuesto Total", "Nivel de Confianza"],
            ["Base Nominal (P50)", "672 hrs", "S/ 40.00", "S/ 26,880.00", "50% (sin reserva de contingencia)"],
            ["Media PERT (T_E)", "694.3 hrs", "S/ 40.00", "S/ 27,772.00", "Esperado estadístico Beta"],
            ["Compromiso (P80)", "810 hrs", "S/ 40.00", "S/ 32,400.00", "80% (con mitigaciones + reserva)"],
        ],
        "footer": "Integrante 2 (BA) · Min 06:00 – 07:00",
    },
    {
        "title": "8. Gestión de Riesgos (ISO 16085) y Matriz de Conciliación",
        "subtitle": "12 riesgos evaluados en matriz 5×5 (umbral ER ≥ 12) previniendo doble contabilización",
        "tag": "Criterio 10",
        "bullets": [
            "Riesgos prioritarios (ER ≥ 12): RT-01 carga imágenes móvil (16), RG-03 scope creep SUNAT (16), RT-03 precios en cero (15), RT-02 consultas sin índices (12), RG-01 calibración (12), RE-01 internet taller (12).",
        ],
        "table": [
            ["Categoría en Matriz de Conciliación", "Horas-Persona", "Sustento Técnico (Sin Doble Conteo)"],
            ["Esfuerzo Base Nominal (P50)", "672 hrs", "Trabajo estándar WBS 1.1 a 1.7 (desarrollo, unitarias y QA básico)"],
            ["Mitigaciones Proactivas (ER ≥ 12)", "+54 hrs", "Compresión RT-01 (16h), Índices RT-02 (8h), Validación RT-03 (10h), RG-01 (10h), Offline RE-01 (10h)"],
            ["Reserva de Contingencia (P80)", "+84 hrs", "Fondo probabilístico Monte Carlo para riesgos residuales y disparadores"],
            ["COMPROMISO INTEGRADO (P80)", "810 hrs", "Presupuesto total defendible S/ 32,400.00 sin doble contabilización"],
        ],
        "footer": "Integrante 2 (BA) · Min 07:00 – 08:00",
    },
    {
        "title": "9. La Solución: Arquitectura del MVP (koki-erp/)",
        "subtitle": "Sistema web funcional que resuelve los 4 cuellos de botella de Mueblería Koki (Sec. 15)",
        "tag": "SOLUCIÓN MVP",
        "bullets": [
            "Stack moderno y liviano: Astro 7 + React 19 + Tailwind CSS v4 + TypeScript estricto (7 páginas compiladas sin errores).",
            "Arquitectura en 3 capas limpias: Dominio puro (reglasNegocio.ts + permisos.ts) · Datos desacoplados (store.ts en localStorage + seed) · Vistas React responsive.",
            "Cierre de recomendación clave: Se implementó Control de Acceso Real por Rol (RBAC) con 4 perfiles operativos y CRUD completo de Almacén.",
        ],
        "table": [
            ["Dolor en Mueblería Koki", "Módulo de la Solución koki-erp/", "Regla / Beneficio Verificable"],
            ["Cuadernos perdidos / arqueos", "/ (Dashboard) y /caja", "KPIs en vivo, anticipo ≥ 50% y comprobante mock SUNAT"],
            ["Cotizaciones lentas e inconsistentes", "/cotizador", "Cálculo paramétrico en vivo (planchas, merma, margen)"],
            ["Bosquejos ambiguos en taller", "/taller y /despacho", "Kanban de estados + Ficha de Despiece imprimible + saldo 0"],
            ["Quiebres de stock y llamadas", "/inventario y /rastreo", "CRUD completo, alertas stock mínimo, retazos y rastreo público"],
        ],
        "footer": "Integrante 3 (DEV-1) · Min 08:00 – 08:45",
    },
    {
        "title": "10. Demostración en Vivo de la Solución (koki-erp/)",
        "subtitle": "Recorrido operativo completo en navegador: http://localhost:4321",
        "tag": "DEMO EN VIVO",
        "bullets": [
            "1. Inicio (/) y /cotizador: Mostrar KPIs en tiempo real y cotizar mueble a medida con fórmula paramétrica y anticipo 50%.",
            "2. /caja (Prueba negativa en vivo): Intentar anticipo < 50% → bloqueo automático → cobrar 50% y generar Pedido + OT + código rastreo.",
            "3. /taller y /despacho: Avanzar estados, editar/imprimir Ficha de Despiece y probar bloqueo de entrega con saldo pendiente.",
            "4. /inventario (CRUD completo): Crear/editar/filtrar insumo, ver alertas de stock crítico y registrar retazo (> 0.50×0.50m).",
            "5. Seguridad RBAC + /rastreo: Cambiar perfil a Transportista (candados y bloqueo de botones) y consultar pedido KOKI-2026 como cliente.",
        ],
        "footer": "Integrante 3 (DEV-1) · Min 08:45 – 12:00 (Demo directa en navegador)",
    },
    {
        "title": "11. Trazabilidad RTM (18 Eslabones) y Bitácora SQA",
        "subtitle": "Verificación estática completa (Sec. 9 del Informe) y Quality Gate Sign-Off Aprobado",
        "tag": "SQA · V&V",
        "bullets": [
            "RTM de 18 Eslabones (100% cobertura): Conecta Necesidad → RF → RN → DFD → UCD → Análisis → Diseño → HU → Sprint → Tarea → Git → PR → Componente → Build → Caso Prueba → Evidencia → Release → Aceptación.",
            "Dictamen Quality Gate Sign-Off: 0 defectos críticos abiertos · Volatilidad 3.2% (< 10%) · APROBADO.",
        ],
        "table": [
            ["Hallazgo SQA", "Defecto Detectado en Auditoría", "Acción Correctiva Cerrada (100%)"],
            ["OBS-01 (H-04)", "DFD 3.3 creaba orden sin validar estado COTIZADA", "Se agregó subproceso 3.1 Validar Estado Cotizada"],
            ["OBS-02 (H-02)", "Notificaciones WhatsApp no pedidas (Gold Plating)", "Eliminado del alcance para respetar WBS 100%"],
            ["OBS-06 / 04", "precio_final como String y RNF-01 sin métrica", "Corregido a Decimal(10,2) y umbral ≤ 1.5s / 300 usuarios"],
            ["OBS-07 (H-05)", "Contingencia 20% arbitraria duplicando costos", "Reemplazada por Matriz de Conciliación P50/P80"],
        ],
        "footer": "Integrante 4 (QA) · Min 12:00 – 13:00",
    },
    {
        "title": "12. Gobernanza SCM y Auditoría ISO/IEC 29110 (90%)",
        "subtitle": "Control de versiones en fbricenop/ANALISIS_SISTEMAS y autocrítica con evidencias reales",
        "tag": "C12 · C13 · C18",
        "bullets": [
            "Líneas Base trazadas a commits reales: LB-01 SRS (efe0736) · LB-02 UML (2cae5a9) · LB-03 MVP RBAC+CRUD (4ca9cd4) · LB-04 Informe 48 págs (7c9fd4b).",
            "Auditoría ISO/IEC 29110 (Perfil Básico VSE): PM = 7/8 (87.5%) · SI = 11/12 (91.7%) → 90.0% global (18/20).",
        ],
        "table": [
            ["Brecha Real Detectada (C18)", "Actividad", "Acción Correctiva (Plan de Mejora)"],
            ["Commits tempranos directos a main (funciona!, huh)", "PM.3", "MC-01: Protección de main, ramas feat/* y Conventional Commits"],
            ["Faltan pruebas unitarias automatizadas (≥ 70%)", "SI.5", "MC-02: Suite node:test / Vitest sobre reglasNegocio.ts y permisos.ts"],
            ["Persistencia MVP en navegador local (localStorage)", "v2", "MC-03: Reemplazar store.ts por API REST + PostgreSQL sin tocar UI"],
        ],
        "footer": "Integrante 4 (QA) · Min 13:00 – 15:00",
    },
    {
        "title": "13. Conclusiones y Cierre del Proyecto",
        "subtitle": "Alineación total entre objetivos, entregables verificables y solución implementada",
        "tag": "Criterio 3",
        "bullets": [
            "Proceso de ingeniería completo: Trazabilidad del 100% (RTM 18 eslabones) desde la entrevista en Mueblería Koki hasta el software ejecutable, con 8/8 hallazgos SQA cerrados.",
            "Viabilidad cuantitativa demostrada: Conteo IFPUG (84 UFP), estimación PERT/Monte Carlo (P80 = 810 h / S/ 32,400) y gestión de 12 riesgos ISO 16085 sin doble contabilización.",
            "Madurez y mejora continua: Cumplimiento del 90% frente al Perfil Básico ISO/IEC 29110 con gobernanza Git trazable y brechas reales documentadas.",
            "Solución funcional y escalable: koki-erp/ resuelve hoy la operación diaria con RBAC y CRUD completo, listo para conectar PostgreSQL y SUNAT OSE en v2.",
        ],
        "footer": "Integrante 4 (QA) · Min 15:00 – 16:00 · ¡Muchas gracias por su atención!",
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
