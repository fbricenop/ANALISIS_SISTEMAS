# -*- coding: utf-8 -*-
"""
Unión Oficial del Informe Final PDF — Mueblería Koki (KOKI-ERP/MES)
-------------------------------------------------------------------
Respeta al 100% (sin alterar ni eliminar gráficos, capturas, diagramas ni tablas)
el archivo base:
  CONTEXTO/Informe_Unificado_Koki.pdf  (44 páginas intactas)

Y adjunta al final el anexo condensado sin duplicados:
  entregbles/SECCIONES_NUEVAS_COMPLEMENTO.md  (Secciones 11 a 15: Acuerdos C5,
  Backlog Refinement C11, Gobernanza SCM C12, Auditoría ISO 29110 detallada C13/C18
  y Evidencia del MVP funcional koki-erp con RBAC y CRUD).

Salida:
  entregbles/SALIDA_INFORME/INFORME_FINAL_UNIFICADO_KOKI.pdf
"""

from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

from pypdf import PdfReader, PdfWriter

from generar_informe_consolidado import markdown_a_html

ROOT = Path(__file__).resolve().parent.parent
BASE_PDF = ROOT / "CONTEXTO" / "Informe_Unificado_Koki.pdf"
COMPLEMENTO_MD = ROOT / "entregbles" / "SECCIONES_NUEVAS_COMPLEMENTO.md"
SALIDA_DIR = ROOT / "entregbles" / "SALIDA_INFORME"
ANEXO_HTML = SALIDA_DIR / "_anexo_complemento.html"
ANEXO_PDF = SALIDA_DIR / "_anexo_complemento.pdf"
FINAL_PDF = SALIDA_DIR / "INFORME_FINAL_UNIFICADO_KOKI.pdf"
TEMP_PROFILE = Path(r"C:\Users\Public\koki_pdf_profile")


def render_anexo_html() -> None:
    md_text = COMPLEMENTO_MD.read_text(encoding="utf-8")
    body_html = markdown_a_html(md_text)
    doc = f"""<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="utf-8" />
  <title>Anexos Complementarios — KOKI-ERP/MES</title>
  <style>
    @page {{ size: A4; margin: 15mm 14mm 15mm 14mm; }}
    body {{ font-family: 'Segoe UI', Calibri, Arial, sans-serif; color: #222; font-size: 9.5pt; line-height: 1.4; margin: 0; }}
    h1 {{ color: #1B2A24; font-size: 15pt; border-bottom: 2px solid #293A32; padding-bottom: 5px; margin: 0 0 8px; }}
    h2 {{ color: #293A32; font-size: 12pt; border-left: 4px solid #A37754; padding-left: 8px; margin: 14px 0 6px; page-break-after: avoid; }}
    h3 {{ color: #A37754; font-size: 10pt; margin: 10px 0 4px; page-break-after: avoid; }}
    p {{ margin: 4px 0 6px; text-align: justify; }}
    ul {{ margin: 4px 0 7px; padding-left: 18px; }}
    li {{ margin-bottom: 3px; }}
    hr {{ border: none; border-top: 1px solid #E7E3DA; margin: 10px 0; }}
    code {{ font-family: Consolas, monospace; font-size: 8.3pt; background: #F3EEE6; padding: 1px 3px; border-radius: 3px; color: #293A32; }}
    table {{ width: 100%; border-collapse: collapse; margin: 6px 0 10px; font-size: 8.4pt; page-break-inside: auto; }}
    tr {{ page-break-inside: avoid; }}
    th {{ background: #293A32; color: #FFFFFF; text-align: left; padding: 4.5px 6px; font-weight: 600; border: 1px solid #293A32; }}
    td {{ padding: 4px 6px; border: 1px solid #D8D3C8; vertical-align: top; }}
    tbody tr:nth-child(even) {{ background: #FBF9F5; }}
  </style>
</head>
<body>
  {body_html}
</body>
</html>
"""
    SALIDA_DIR.mkdir(parents=True, exist_ok=True)
    ANEXO_HTML.write_text(doc, encoding="utf-8")


def html_a_pdf() -> None:
    chrome = Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe")
    edge = Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe")
    browser = chrome if chrome.exists() else edge
    if not browser.exists():
        raise RuntimeError("No se encontró Chrome ni Edge para renderizar el anexo PDF.")

    cmd = [
        str(browser),
        "--headless=new",
        "--disable-gpu",
        "--no-pdf-header-footer",
        f"--user-data-dir={TEMP_PROFILE}",
        f"--print-to-pdf={ANEXO_PDF.resolve()}",
        ANEXO_HTML.resolve().as_uri(),
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
    if res.returncode != 0 or not ANEXO_PDF.exists():
        raise RuntimeError(f"Fallo al generar anexo PDF: {res.stderr}")
    shutil.rmtree(TEMP_PROFILE, ignore_errors=True)


def unir_pdfs() -> tuple[int, int, int]:
    if not BASE_PDF.exists():
        raise FileNotFoundError(f"No se encontró el PDF base: {BASE_PDF}")

    base_reader = PdfReader(str(BASE_PDF))
    anexo_reader = PdfReader(str(ANEXO_PDF))

    writer = PdfWriter()
    for page in base_reader.pages:
        writer.add_page(page)
    for page in anexo_reader.pages:
        writer.add_page(page)

    with FINAL_PDF.open("wb") as f:
        writer.write(f)

    # Limpieza de archivos temporales intermedios
    ANEXO_HTML.unlink(missing_ok=True)
    ANEXO_PDF.unlink(missing_ok=True)

    return len(base_reader.pages), len(anexo_reader.pages), len(writer.pages)


def main() -> None:
    render_anexo_html()
    html_a_pdf()
    p_base, p_anexo, p_total = unir_pdfs()
    print(f"PDF FINAL GENERADO CORRECTAMENTE: {FINAL_PDF}")
    print(f"  - Páginas base intactas (Informe_Unificado_Koki.pdf): {p_base}")
    print(f"  - Páginas anexos nuevos condensados (Sec. 11–15):     {p_anexo}")
    print(f"  - Total páginas del informe final:                    {p_total}")
    print(f"  - Tamaño final:                                       {FINAL_PDF.stat().st_size:,} bytes")


if __name__ == "__main__":
    main()
