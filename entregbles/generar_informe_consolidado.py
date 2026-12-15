# -*- coding: utf-8 -*-
"""
Script de Consolidación Sin Duplicados — Mueblería Koki (KOKI-ERP/MES)
----------------------------------------------------------------------
Toma como base el contenido del Informe Unificado de CONTEXTO/:
  - entregbles/BASE_INFORME_UNIFICADO.md (Secciones 1 a 10 íntegras)
y adiciona únicamente las secciones nuevas / complementarias:
  - entregbles/SECCIONES_NUEVAS_COMPLEMENTO.md (Secciones 11 a 15: Acuerdos,
    Backlog Refinement, Gobernanza SCM, Auditoría ISO 29110 detallada y Evidencia MVP)
obviando lo que ya está cubierto en ambos documentos.

Genera en `entregbles/SALIDA_INFORME/`:
  1. INFORME_FINAL_UNIFICADO_KOKI.docx  (Word limpio sin duplicados, 100% stdlib)
  2. INFORME_FINAL_UNIFICADO_KOKI.md    (Markdown unificado)
  3. INFORME_FINAL_UNIFICADO_KOKI.html  (HTML listo para imprimir a PDF)

Uso:
  python entregbles/generar_informe_consolidado.py
  python entregbles/generar_informe_consolidado.py --incluir-guion
"""

from __future__ import annotations

import argparse
import html
import re
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parent.parent
ENTREGABLES_DIR = ROOT / "entregbles"
SALIDA_DIR = ENTREGABLES_DIR / "SALIDA_INFORME"

# Usamos el .docx existente solo como contenedor OOXML válido (estilos/relaciones)
TEMPLATE_DOCX = (
    ROOT
    / "ESQUEMAS"
    / "INFORME_Analisis_Sistemas_Muebleria_Koki_UNJBG _piero_version.docx"
)

BASE_UNIFICADO_MD = ENTREGABLES_DIR / "BASE_INFORME_UNIFICADO.md"
COMPLEMENTO_NUEVO_MD = ENTREGABLES_DIR / "SECCIONES_NUEVAS_COMPLEMENTO.md"
GUION_MD = ENTREGABLES_DIR / "09_GUION_EXPOSICION_4_PERSONAS.md"

W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
XML_NS = "http://www.w3.org/XML/1998/namespace"


def w_tag(name: str) -> str:
    return f"{{{W_NS}}}{name}"


def limpiar_latex_inline(texto: str) -> str:
    t = texto.replace("$$", "").replace("$", "")
    for orig, rep in (
        (r"\dfrac", ""),
        (r"\times", "×"),
        (r"\le", "≤"),
        (r"\ge", "≥"),
        (r"\pm", "±"),
        (r"\sigma", "σ"),
        (r"\sum", "Σ"),
        (r"\sqrt", "√"),
        (r"\rightarrow", "→"),
        (r"\mathbf", ""),
        (r"\text", ""),
    ):
        t = t.replace(orig, rep)
    return t


def parse_inline_segments(text: str) -> list[tuple[str, bool, bool, bool]]:
    """Devuelve lista de (texto, bold, italic, code)."""
    text = limpiar_latex_inline(text)
    pattern = re.compile(r"(\*\*[^*]+\*\*|`[^`]+`|\*[^*]+\*)")
    parts: list[tuple[str, bool, bool, bool]] = []
    pos = 0
    for m in pattern.finditer(text):
        if m.start() > pos:
            parts.append((text[pos : m.start()], False, False, False))
        token = m.group(0)
        if token.startswith("**") and token.endswith("**"):
            parts.append((token[2:-2], True, False, False))
        elif token.startswith("`") and token.endswith("`"):
            parts.append((token[1:-1], False, False, True))
        elif token.startswith("*") and token.endswith("*"):
            parts.append((token[1:-1], False, True, False))
        pos = m.end()
    if pos < len(text):
        parts.append((text[pos:], False, False, False))
    return parts or [("", False, False, False)]


def crear_parrafo_xml(
    text: str,
    *,
    size_half_pt: int = 21,
    bold: bool = False,
    italic: bool = False,
    color_hex: str | None = None,
    space_before: int = 50,
    space_after: int = 90,
    indent_left: int = 0,
    shading_hex: str | None = None,
    page_break_before: bool = False,
    monospace: bool = False,
) -> ET.Element:
    p = ET.Element(w_tag("p"))
    pPr = ET.SubElement(p, w_tag("pPr"))
    if page_break_before:
        ET.SubElement(pPr, w_tag("pageBreakBefore"))
    spacing = ET.SubElement(pPr, w_tag("spacing"))
    spacing.set(w_tag("before"), str(space_before))
    spacing.set(w_tag("after"), str(space_after))
    if indent_left:
        ind = ET.SubElement(pPr, w_tag("ind"))
        ind.set(w_tag("left"), str(indent_left))
    if shading_hex:
        shd = ET.SubElement(pPr, w_tag("shd"))
        shd.set(w_tag("val"), "clear")
        shd.set(w_tag("color"), "auto")
        shd.set(w_tag("fill"), shading_hex)

    segments = (
        [(text, bold, italic, True)]
        if monospace
        else parse_inline_segments(text)
    )
    for seg_text, seg_bold, seg_italic, seg_code in segments:
        r = ET.SubElement(p, w_tag("r"))
        rPr = ET.SubElement(r, w_tag("rPr"))
        rFonts = ET.SubElement(rPr, w_tag("rFonts"))
        font = "Consolas" if (monospace or seg_code) else "Calibri"
        rFonts.set(w_tag("ascii"), font)
        rFonts.set(w_tag("hAnsi"), font)
        if bold or seg_bold:
            ET.SubElement(rPr, w_tag("b"))
        if italic or seg_italic:
            ET.SubElement(rPr, w_tag("i"))
        sz = ET.SubElement(rPr, w_tag("sz"))
        sz.set(
            w_tag("val"),
            str(size_half_pt - (2 if seg_code and not monospace else 0)),
        )
        if color_hex:
            c = ET.SubElement(rPr, w_tag("color"))
            c.set(w_tag("val"), color_hex)
        t = ET.SubElement(r, w_tag("t"))
        t.set(f"{{{XML_NS}}}space", "preserve")
        t.text = seg_text
    return p


def crear_tabla_xml(rows: list[list[str]]) -> ET.Element:
    tbl = ET.Element(w_tag("tbl"))
    tblPr = ET.SubElement(tbl, w_tag("tblPr"))
    tblW = ET.SubElement(tblPr, w_tag("tblW"))
    tblW.set(w_tag("w"), "5000")
    tblW.set(w_tag("type"), "pct")
    borders = ET.SubElement(tblPr, w_tag("tblBorders"))
    for side in ("top", "left", "bottom", "right", "insideH", "insideV"):
        b = ET.SubElement(borders, w_tag(side))
        b.set(w_tag("val"), "single")
        b.set(w_tag("sz"), "4")
        b.set(w_tag("space"), "0")
        b.set(w_tag("color"), "CCCCCC")

    for r_idx, row in enumerate(rows):
        tr = ET.SubElement(tbl, w_tag("tr"))
        is_header = r_idx == 0
        for cell_text in row:
            tc = ET.SubElement(tr, w_tag("tc"))
            tcPr = ET.SubElement(tc, w_tag("tcPr"))
            if is_header:
                shd = ET.SubElement(tcPr, w_tag("shd"))
                shd.set(w_tag("val"), "clear")
                shd.set(w_tag("color"), "auto")
                shd.set(w_tag("fill"), "293A32")
            clean_cell = cell_text.replace("<br>", " / ").replace("<br/>", " / ").strip()
            p = crear_parrafo_xml(
                clean_cell,
                size_half_pt=18,
                bold=is_header,
                color_hex="FFFFFF" if is_header else "222222",
                space_before=40,
                space_after=40,
            )
            tc.append(p)
    return tbl


def parse_md_table(lines: list[str], start: int) -> tuple[list[list[str]], int]:
    rows: list[list[str]] = []
    i = start
    while i < len(lines) and lines[i].strip().startswith("|"):
        raw = lines[i].strip().strip("|")
        cells = [c.strip() for c in raw.split("|")]
        if not all(re.match(r"^:?-{2,}:?$", c) or c == "" for c in cells):
            rows.append(cells)
        i += 1
    return rows, i


def markdown_a_elementos_docx(
    md_text: str, *, page_break_start: bool = False
) -> list[ET.Element]:
    elements: list[ET.Element] = []
    lines = md_text.splitlines()
    i = 0
    in_code = False
    code_buf: list[str] = []
    first_block = True

    while i < len(lines):
        line = lines[i]
        stripped = line.strip()

        if stripped.startswith("```"):
            if in_code:
                elements.append(
                    crear_parrafo_xml(
                        "\n".join(code_buf) if code_buf else " ",
                        size_half_pt=16,
                        color_hex="333333",
                        shading_hex="F4F2EE",
                        space_before=60,
                        space_after=80,
                        indent_left=240,
                        monospace=True,
                    )
                )
                code_buf = []
                in_code = False
            else:
                in_code = True
            i += 1
            continue

        if in_code:
            code_buf.append(line)
            i += 1
            continue

        if not stripped or stripped == "---":
            i += 1
            continue

        if stripped.startswith("|") and i + 1 < len(lines) and "|" in lines[i + 1]:
            rows, next_i = parse_md_table(lines, i)
            if rows:
                elements.append(crear_tabla_xml(rows))
                elements.append(crear_parrafo_xml("", space_before=0, space_after=60))
            i = next_i
            first_block = False
            continue

        pb = page_break_start and first_block
        if stripped.startswith("### "):
            elements.append(
                crear_parrafo_xml(
                    stripped[4:],
                    size_half_pt=22,
                    bold=True,
                    color_hex="A37754",
                    space_before=140,
                    space_after=60,
                    page_break_before=pb,
                )
            )
        elif stripped.startswith("## "):
            elements.append(
                crear_parrafo_xml(
                    stripped[3:],
                    size_half_pt=25,
                    bold=True,
                    color_hex="293A32",
                    space_before=200,
                    space_after=90,
                    page_break_before=pb,
                )
            )
        elif stripped.startswith("# "):
            elements.append(
                crear_parrafo_xml(
                    stripped[2:],
                    size_half_pt=30,
                    bold=True,
                    color_hex="1B2A24",
                    space_before=160,
                    space_after=110,
                    page_break_before=pb,
                )
            )
        elif stripped.startswith("> "):
            elements.append(
                crear_parrafo_xml(
                    stripped[2:],
                    size_half_pt=20,
                    color_hex="444444",
                    shading_hex="FBF9F5",
                    indent_left=360,
                    page_break_before=pb,
                )
            )
        elif re.match(r"^([-*]|\d+\.)\s+", stripped):
            texto_item = re.sub(r"^([-*]|\d+\.)\s+", "• ", stripped)
            elements.append(
                crear_parrafo_xml(
                    texto_item,
                    size_half_pt=21,
                    indent_left=360,
                    space_before=30,
                    space_after=50,
                    page_break_before=pb,
                )
            )
        else:
            elements.append(
                crear_parrafo_xml(
                    stripped,
                    size_half_pt=21,
                    space_before=40,
                    space_after=80,
                    page_break_before=pb,
                )
            )
        first_block = False
        i += 1

    return elements


def construir_docx_unificado(bloques: list[tuple[Path, bool]], destino: Path) -> None:
    if not TEMPLATE_DOCX.exists():
        raise FileNotFoundError(f"No se encontró la plantilla DOCX: {TEMPLATE_DOCX}")

    ET.register_namespace("w", W_NS)
    with zipfile.ZipFile(TEMPLATE_DOCX, "r") as zin:
        root = ET.fromstring(zin.read("word/document.xml"))
        body = root.find(w_tag("body"))
        if body is None:
            raise RuntimeError("Estructura inválida en word/document.xml")

        # Conservamos <w:sectPr> (márgenes y tamaño de página) y limpiamos el cuerpo
        sect_pr = body.find(w_tag("sectPr"))
        for child in list(body):
            if child is not sect_pr:
                body.remove(child)

        insert_idx = 0
        for ruta, salto_pagina in bloques:
            md_text = ruta.read_text(encoding="utf-8")
            for el in markdown_a_elementos_docx(md_text, page_break_start=salto_pagina):
                body.insert(insert_idx, el)
                insert_idx += 1

        nuevo_doc_xml = ET.tostring(root, encoding="utf-8", xml_declaration=True)
        with zipfile.ZipFile(destino, "w", compression=zipfile.ZIP_DEFLATED) as zout:
            for item in zin.infolist():
                if item.filename == "word/document.xml":
                    zout.writestr(item, nuevo_doc_xml)
                else:
                    zout.writestr(item, zin.read(item.filename))


def construir_md_y_html(
    bloques: list[tuple[Path, bool]], destino_md: Path, destino_html: Path
) -> None:
    md_completo = "\n\n---\n\n".join(
        ruta.read_text(encoding="utf-8") for ruta, _ in bloques
    )
    destino_md.write_text(md_completo, encoding="utf-8")

    secciones_html = []
    for ruta, salto in bloques:
        cls = ' class="salto"' if salto else ""
        secciones_html.append(
            f"<section{cls}><pre>{html.escape(ruta.read_text(encoding='utf-8'))}</pre></section>"
        )

    doc_html = f"""<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="utf-8" />
  <title>Informe Final Unificado — KOKI-ERP/MES (Sin Duplicados)</title>
  <style>
    body {{ font-family: Calibri, Segoe UI, sans-serif; max-width: 960px; margin: 24px auto; color: #222; line-height: 1.45; padding: 0 16px; }}
    .salto {{ page-break-before: always; }}
    pre {{ white-space: pre-wrap; font-family: Consolas, monospace; font-size: 12px; background: #FBF9F5; border: 1px solid #E7E3DA; padding: 14px; border-radius: 8px; }}
    @media print {{ body {{ margin: 0; }} }}
  </style>
</head>
<body>
  {''.join(secciones_html)}
</body>
</html>
"""
    destino_html.write_text(doc_html, encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Genera el Informe Final Unificado (base CONTEXTO + secciones nuevas sin duplicados)."
    )
    parser.add_argument(
        "--incluir-guion",
        action="store_true",
        help="Adjunta también 09_GUION_EXPOSICION_4_PERSONAS.md al final.",
    )
    args = parser.parse_args()

    bloques: list[tuple[Path, bool]] = [
        (BASE_UNIFICADO_MD, False),
        (COMPLEMENTO_NUEVO_MD, True),
    ]
    if args.incluir_guion and GUION_MD.exists():
        bloques.append((GUION_MD, True))

    SALIDA_DIR.mkdir(parents=True, exist_ok=True)
    out_docx = SALIDA_DIR / "INFORME_FINAL_UNIFICADO_KOKI.docx"
    out_md = SALIDA_DIR / "INFORME_FINAL_UNIFICADO_KOKI.md"
    out_html = SALIDA_DIR / "INFORME_FINAL_UNIFICADO_KOKI.html"

    construir_docx_unificado(bloques, out_docx)
    construir_md_y_html(bloques, out_md, out_html)

    print("Informe Final Unificado (sin duplicados) generado correctamente:")
    print(f"  - Word (.docx):     {out_docx}")
    print(f"  - Markdown (.md):   {out_md}")
    print(f"  - HTML (impresión): {out_html}")


if __name__ == "__main__":
    main()
