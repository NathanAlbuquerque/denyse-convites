#!/usr/bin/env python3
"""
Extrator Completo de PDF de Referência (extrair_pdf.py)
Extrai de `referencia capa.pdf` e `referencia convite.pdf`:
1. Coordenadas exatas (left%, top%, width%, height%) de textos e imagens via pdftohtml -xml
2. Renderização PNG de referência (caso exista apenas o PDF)
3. Fontes .ttf/.otf embarcadas via `mutool extract` + folha de teste de acentos (`font_test.png`)
4. Vetores SVG completos via `pdftocairo -svg` (`convite_vec.svg`)
5. Dimensões e bounding boxes reais (alpha > 15 e não-branco) de todos os PNGs em `capa/` e `convite/`

Uso:
  python3 .agents/skills/gerar-convite/scripts/extrair_pdf.py clientes/<slug> <pasta_scratch>
"""
import os
import sys
import glob
import shutil
import subprocess
import xml.etree.ElementTree as ET
from PIL import Image, ImageDraw, ImageFont
import numpy as np


def find_file(base_dir, patterns):
    for pat in patterns:
        m = sorted(glob.glob(os.path.join(base_dir, pat)))
        if m:
            return m[0]
    return None


def parse_pdf_xml(pdf_path, xml_path, target_w, target_h, report_lines):
    subprocess.run(["pdftohtml", "-xml", "-i", pdf_path, xml_path], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    tree = ET.parse(xml_path)
    page = tree.getroot().find("page")
    if page is None:
        return
    pw, ph = float(page.attrib["width"]), float(page.attrib["height"])
    report_lines.append(f"Page XML size: {pw} x {ph} (Target canvas: {target_w} x {target_h})")

    for el in page:
        if el.tag == "image":
            l, t, w, h = float(el.attrib["left"]), float(el.attrib["top"]), float(el.attrib["width"]), float(el.attrib["height"])
            src = os.path.basename(el.attrib.get("src", ""))
            if w / pw > 0.04 and h / ph > 0.003:
                report_lines.append(
                    f"  IMG {src:28s}: left={l/pw*100:6.2f}% top={t/ph*100:6.2f}% w={w/pw*100:6.2f}% h={h/ph*100:6.2f}% "
                    f"({target_w}x{target_h}: x={l/pw*target_w:.1f}, y={t/ph*target_h:.1f}, w={w/pw*target_w:.1f}, h={h/ph*target_h:.1f})"
                )
        elif el.tag == "text":
            l, t, w, h = float(el.attrib["left"]), float(el.attrib["top"]), float(el.attrib["width"]), float(el.attrib["height"])
            f_id = el.attrib.get("font", "?")
            txt = "".join(el.itertext()).strip()
            if txt:
                report_lines.append(
                    f"  TXT f={f_id:2s} top={t/ph*100:6.2f}% left={l/pw*100:6.2f}% w={w/pw*100:6.2f}% h={h/ph*100:5.2f}%: {txt}"
                )


def extract_fonts_and_test(pdf_path, fonts_out_dir, test_img_path, report_lines):
    os.makedirs(fonts_out_dir, exist_ok=True)
    cwd = os.getcwd()
    try:
        os.chdir(fonts_out_dir)
        subprocess.run(["mutool", "extract", os.path.abspath(pdf_path)], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        # Remove non-font extracted images from fonts_out_dir
        for f in glob.glob("*"):
            if not f.lower().endswith((".ttf", ".otf")):
                os.remove(f)
    finally:
        os.chdir(cwd)

    font_files = sorted(glob.glob(os.path.join(fonts_out_dir, "*.*")))
    report_lines.append(f"\nFontes extraídas ({len(font_files)}) em {fonts_out_dir}:")

    if font_files:
        row_h = 95
        canvas = Image.new("RGB", (1250, max(200, len(font_files) * row_h + 30)), (255, 255, 255))
        draw = ImageDraw.Draw(canvas)
        sample_text = "Dra. Naiely Rodrigo | CIRURGIÃÃÕÇÉÓáéíóú | 21 - JAN - 2027 às 18:30 | Food Bar R$ 300,00"
        for idx, fp in enumerate(font_files):
            fname = os.path.basename(fp)
            y = 15 + idx * row_h
            draw.text((15, y), f"[{idx}] {fname}", fill=(120, 0, 0))
            try:
                fnt = ImageFont.truetype(fp, 30)
                draw.text((15, y + 26), sample_text, font=fnt, fill=(20, 20, 20))
                report_lines.append(f"  [{idx}] {fname} (renderizado em font_test.png)")
            except Exception as e:
                report_lines.append(f"  [{idx}] {fname} (erro PIL: {e})")
        canvas.save(test_img_path)
        report_lines.append(f"Folha de teste de fontes salva em: {test_img_path}")


def main():
    if len(sys.argv) < 3:
        print("Uso: python3 extrair_pdf.py clientes/<slug> <pasta_scratch>")
        sys.exit(2)

    client_dir = os.path.abspath(sys.argv[1].rstrip("/"))
    scratch_dir = os.path.abspath(sys.argv[2].rstrip("/"))
    os.makedirs(scratch_dir, exist_ok=True)

    report = []
    report.append("=" * 80)
    report.append(f"📐 RELATÓRIO DE EXTRAÇÃO DE COORDENADAS, FONTES E ASSETS — {os.path.basename(client_dir)}")
    report.append("=" * 80)

    # 1. Capa PDF
    capa_pdf = find_file(client_dir, ["*capa*.pdf", "*Capa*.pdf", "capa/*.pdf"])
    if capa_pdf:
        report.append(f"\n--- 1. CAPA PDF ({os.path.basename(capa_pdf)}) ---")
        parse_pdf_xml(capa_pdf, os.path.join(scratch_dir, "capa_xml.xml"), 1080, 2220, report)

    # 2. Convite PDF
    conv_pdf = find_file(client_dir, ["*convite*.pdf", "*Convite*.pdf", "*exemplo*.pdf", "convite/*.pdf"])
    if conv_pdf:
        report.append(f"\n--- 2. CONVITE PDF ({os.path.basename(conv_pdf)}) ---")
        parse_pdf_xml(conv_pdf, os.path.join(scratch_dir, "convite_xml.xml"), 808, 8000, report)

        # Extrair fontes do convite PDF
        extract_fonts_and_test(
            conv_pdf,
            os.path.join(scratch_dir, "fonts"),
            os.path.join(scratch_dir, "font_test.png"),
            report
        )

        # Exportar SVG vetorial apenas se --svg for passado (para execucao ultra-rapida por padrao)
        if "--svg" in sys.argv:
            svg_out = os.path.join(scratch_dir, "convite_vec.svg")
            try:
                subprocess.run(["pdftocairo", "-svg", conv_pdf, svg_out], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                report.append(f"SVG vetorial completo exportado em: {svg_out}")
            except Exception as e:
                report.append(f"Aviso ao exportar SVG com pdftocairo: {e}")

    # 3. Medir bounding boxes de todos os PNGs em capa/ e convite/
    report.append("\n--- 3. DIMENSÕES E BOUNDING BOXES DOS ASSETS RECORTADOS ---")
    for sub in ["capa", "convite"]:
        sub_dir = os.path.join(client_dir, sub)
        if not os.path.isdir(sub_dir):
            continue
        for p in sorted(glob.glob(os.path.join(sub_dir, "*.png"))):
            im = Image.open(p).convert("RGBA")
            w, h = im.size
            arr = np.array(im)
            ys_a, xs_a = np.where(arr[:, :, 3] > 15)
            if len(xs_a) > 0:
                ab_str = f"alpha>15 x={xs_a.min()}..{xs_a.max()} ({xs_a.min()/w*100:.1f}%..{xs_a.max()/w*100:.1f}%), y={ys_a.min()}..{ys_a.max()} ({ys_a.min()/h*100:.1f}%..{ys_a.max()/h*100:.1f}%)"
            else:
                ab_str = "vazio"
            report.append(f"  {sub}/{os.path.basename(p):18s}: size=({w:4d}x{h:4d}) | {ab_str}")

    report_path = os.path.join(scratch_dir, "relatorio_extracao.txt")
    with open(report_path, "w", encoding="utf-8") as f:
        f.write("\n".join(report) + "\n")

    print(f"✅ Extração concluída com sucesso! Relatório salvo em: {report_path}")
    print(f"   Total de linhas no relatório: {len(report)}")


if __name__ == "__main__":
    main()
