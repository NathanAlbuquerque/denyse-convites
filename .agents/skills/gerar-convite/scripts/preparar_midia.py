#!/usr/bin/env python3
"""
Preparador de Mídia, Áudio e Meta Assets (preparar_midia.py)
1. Copia automaticamente `efeito-abertura.mp3` e `efeito-polaroid.mp3` de um convite padrão do repositório
   caso não estejam na pasta do cliente.
2. Corta fisicamente `som-de-fundo.mp3` via `ffmpeg -ss <tempo>` caso uma minutagem inicial (> 00:00)
   seja informada (garantindo 100% de compatibilidade com iPhone/Safari iOS).
3. Gera `og-image.jpg` (1200x630) a partir da referência da capa (ou `capa/fundo.png`) e
   `favicon.png` (128x128) recortado do selo (`capa/selo.png`).

Uso:
  python3 .agents/skills/gerar-convite/scripts/preparar_midia.py clientes/<slug> [--start-time 00:00]
"""
import os
import sys
import glob
import shutil
import argparse
import subprocess
from PIL import Image, ImageFilter, ImageEnhance


def find_first(base_dir, patterns):
    for pat in patterns:
        m = sorted(glob.glob(os.path.join(base_dir, pat)))
        if m:
            return m[0]
    return None


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("client_dir", help="Caminho da pasta do cliente (ex: clientes/nome-cliente)")
    parser.add_argument("--start-time", default="00:00", help="Minutagem inicial da música (ex: 00:15)")
    args = parser.parse_args()

    client_dir = os.path.abspath(args.client_dir.rstrip("/"))
    repo_root = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../.."))

    # 1. Copiar efeitos sonoros padrão se ausentes
    for sfx_name in ["efeito-abertura.mp3", "efeito-polaroid.mp3"]:
        dst = os.path.join(client_dir, sfx_name)
        if not os.path.isfile(dst):
            # Procurar em clientes existentes
            candidates = glob.glob(os.path.join(repo_root, "clientes", "*", sfx_name))
            if candidates:
                shutil.copy2(candidates[0], dst)
                print(f"✅ Efeito padrão copiado: {sfx_name} (de {os.path.basename(os.path.dirname(candidates[0]))})")
            else:
                print(f"⚠️  Efeito {sfx_name} não encontrado no repositório.")
        else:
            print(f"✅ Efeito já presente na pasta do cliente: {sfx_name}")

    # 2. Verificar som-de-fundo.mp3 e cortar com ffmpeg se start-time != 00:00
    bg_music = find_first(client_dir, ["som-de-fundo.mp3", "musicas/som-de-fundo.mp3"])
    if bg_music and os.path.dirname(bg_music) != client_dir:
        # Normalizar na raiz do cliente conforme PADROES_E_REGRAS.md
        dst_music = os.path.join(client_dir, "som-de-fundo.mp3")
        if not os.path.isfile(dst_music):
            shutil.move(bg_music, dst_music)
            bg_music = dst_music

    start_clean = args.start_time.strip()
    if bg_music and start_clean not in ("00:00", "0:00", "0", "0s", ""):
        tmp_out = os.path.join(client_dir, "som-de-fundo-cut.mp3")
        print(f"✂️  Cortando {os.path.basename(bg_music)} a partir de {start_clean} via ffmpeg (compatibilidade iOS/Safari)...")
        subprocess.run([
            "ffmpeg", "-y", "-ss", start_clean, "-i", bg_music,
            "-acodec", "libmp3lame", "-q:a", "2", tmp_out
        ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        os.replace(tmp_out, bg_music)
        print(f"✅ Áudio cortado fisicamente em {start_clean}: {bg_music}")
    elif bg_music:
        print(f"✅ Áudio principal mantido em 00:00 (sem corte): {bg_music}")

    # 3. Gerar og-image.jpg (1200x630)
    capa_src = find_first(client_dir, [
        "*capa*.png", "*Capa*.png", "capa/*referencia*.png", "capa/fundo*.png", "capa/fundo*.jpg"
    ])
    if capa_src:
        capa_im = Image.open(capa_src).convert("RGB")
        bg = capa_im.resize((1200, 630), Image.Resampling.LANCZOS).filter(ImageFilter.GaussianBlur(28))
        bg = ImageEnhance.Brightness(bg).enhance(0.55)
        fg_h = 630
        fg_w = int(round(capa_im.width * (fg_h / capa_im.height)))
        fg = capa_im.resize((fg_w, fg_h), Image.Resampling.LANCZOS)
        bg.paste(fg, ((1200 - fg_w) // 2, 0))
        og_path = os.path.join(client_dir, "og-image.jpg")
        bg.save(og_path, quality=90, optimize=True)
        print(f"✅ Gerado og-image.jpg (1200x630) a partir de {os.path.basename(capa_src)}")

    # 4. Gerar favicon.png (128x128) a partir de capa/selo.png
    selo_src = find_first(client_dir, ["capa/selo*.png", "capa/*selo*.png"])
    if selo_src:
        selo = Image.open(selo_src).convert("RGBA")
        ab = selo.split()[3].getbbox()
        if ab:
            selo = selo.crop(ab)
        selo_fav = selo.resize((128, 128), Image.Resampling.LANCZOS)
        fav_path = os.path.join(client_dir, "favicon.png")
        selo_fav.save(fav_path, optimize=True)
        print(f"✅ Gerado favicon.png (128x128) a partir de {os.path.basename(selo_src)}")


if __name__ == "__main__":
    main()
