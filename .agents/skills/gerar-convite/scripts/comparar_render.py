#!/usr/bin/env python3
"""
Gerador de Comparativo Visual Lado a Lado no Google Chrome (comparar_render.py)
Renderiza a Capa (1080x2220) e o Convite Completo (808x8000) em Headless Chrome (2x Retina)
e monta imagens comparativas lado a lado:
  [ESQUERDA: Referência Original (PNG/PDF)] vs. [DIREITA: HTML Renderizado]

Uso:
  python3 .agents/skills/gerar-convite/scripts/comparar_render.py clientes/<slug> <pasta_saida>
"""
import os
import sys
import glob
import time
import socket
import subprocess
import numpy as np
from PIL import Image


def get_free_port():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def find_first(base_dir, patterns):
    for pat in patterns:
        m = sorted(glob.glob(os.path.join(base_dir, pat)))
        if m:
            return m[0]
    return None


def ensure_ref_png(client_dir, out_dir, prefix, patterns_png, patterns_pdf, target_size):
    png_path = find_first(client_dir, patterns_png)
    if png_path:
        return Image.open(png_path).convert("RGB").resize(target_size, Image.Resampling.LANCZOS)
    pdf_path = find_first(client_dir, patterns_pdf)
    if pdf_path:
        out_prefix = os.path.join(out_dir, f"ref_{prefix}_from_pdf")
        subprocess.run(["pdftoppm", "-png", "-r", "150", "-singlefile", pdf_path, out_prefix], check=True)
        return Image.open(out_prefix + ".png").convert("RGB").resize(target_size, Image.Resampling.LANCZOS)
    return None


def main():
    if len(sys.argv) < 3:
        print("Uso: python3 comparar_render.py clientes/<slug> <pasta_saida>")
        sys.exit(2)

    client_dir = os.path.abspath(sys.argv[1].rstrip("/"))
    out_dir = os.path.abspath(sys.argv[2].rstrip("/"))
    os.makedirs(out_dir, exist_ok=True)

    repo_root = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../.."))
    rel_client = os.path.relpath(client_dir, repo_root)
    port = get_free_port()

    srv = subprocess.Popen(
        ["python3", "-m", "http.server", str(port)],
        cwd=repo_root,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )
    time.sleep(0.4)

    render_capa_path = os.path.join(out_dir, "render_capa.png")
    render_conv_path = os.path.join(out_dir, "render_convite.png")

    try:
        subprocess.run([
            "/usr/bin/google-chrome", "--headless=new", "--disable-gpu", "--hide-scrollbars",
            "--force-device-scale-factor=2", "--window-size=500,1115",
            "--virtual-time-budget=2500",
            f"--screenshot={render_capa_path}",
            f"http://127.0.0.1:{port}/{rel_client}/"
        ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

        subprocess.run([
            "/usr/bin/google-chrome", "--headless=new", "--disable-gpu", "--hide-scrollbars",
            "--force-device-scale-factor=2", "--window-size=500,5040",
            "--virtual-time-budget=3000",
            f"--screenshot={render_conv_path}",
            f"http://127.0.0.1:{port}/{rel_client}/?open=1"
        ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    finally:
        srv.terminate()

    # 1. Montar comparativo da Capa (540x1110 cada lado)
    im_capa = Image.open(render_capa_path).convert("RGB")
    arr_c = np.array(im_capa)
    ys = np.where(np.any(arr_c > 35, axis=(1, 2)))[0]
    y_top = int(ys.min()) if len(ys) > 0 else 0
    capa_crop = im_capa.crop((0, y_top, 1000, y_top + 2055)).resize((540, 1110), Image.Resampling.LANCZOS)

    ref_capa = ensure_ref_png(
        client_dir, out_dir, "capa",
        ["*capa*.png", "*Capa*.png", "capa/*referencia*.png"],
        ["*capa*.pdf", "*Capa*.pdf", "capa/*.pdf"],
        (540, 1110)
    )
    if ref_capa:
        comp_capa = Image.new("RGB", (1092, 1110), (28, 28, 28))
        comp_capa.paste(ref_capa, (0, 0))
        comp_capa.paste(capa_crop, (552, 0))
        comp_capa_out = os.path.join(out_dir, "compare_capa.jpg")
        comp_capa.save(comp_capa_out, quality=90)
        print(f"✅ Comparativo da Capa salvo em: {comp_capa_out}")

    # 2. Montar comparativos do Convite (4 faixas verticais de 808x8000)
    im_conv = Image.open(render_conv_path).convert("RGB").crop((0, 0, 1000, 9901)).resize((808, 8000), Image.Resampling.LANCZOS)
    ref_conv = ensure_ref_png(
        client_dir, out_dir, "convite",
        ["*convite*.png", "*Convite*.png", "*exemplo*.png", "convite/*referencia*.png"],
        ["*convite*.pdf", "*Convite*.pdf", "*exemplo*.pdf", "convite/*.pdf"],
        (808, 8000)
    )
    if ref_conv:
        slices = [(0, 1950), (1850, 3800), (3700, 5750), (5650, 8000)]
        for idx, (y0, y1) in enumerate(slices, 1):
            comp = Image.new("RGB", (808 * 2 + 16, y1 - y0), (28, 28, 28))
            comp.paste(ref_conv.crop((0, y0, 808, y1)), (0, 0))
            comp.paste(im_conv.crop((0, y0, 808, y1)), (808 + 16, 0))
            out_slice = os.path.join(out_dir, f"compare_convite_{idx}.jpg")
            comp.save(out_slice, quality=89)
            print(f"✅ Comparativo do Convite (Faixa {idx}: y={y0}..{y1}) salvo em: {out_slice}")


if __name__ == "__main__":
    main()
