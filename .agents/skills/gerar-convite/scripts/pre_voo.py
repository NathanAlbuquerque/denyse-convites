#!/usr/bin/env python3
"""
Script de Pré-Voo Estrito Bloqueante (pre_voo.py)
Verifica se a pasta do cliente possui todos os arquivos de referência, assets recortados
e campos obrigatórios no(s) arquivo(s) informacoes.txt antes de iniciar a geração do convite.

Uso:
  python3 .agents/skills/gerar-convite/scripts/pre_voo.py clientes/<slug>
"""
import os
import re
import sys
import glob


def find_first(base_dir, patterns):
    for pat in patterns:
        matches = sorted(glob.glob(os.path.join(base_dir, pat)))
        if matches:
            return matches
    return []


def main():
    if len(sys.argv) < 2:
        print("Uso: python3 pre_voo.py clientes/<slug>")
        sys.exit(2)

    client_dir = sys.argv[1].rstrip("/")
    if not os.path.isdir(client_dir):
        print(f"❌ ERRO: Pasta do cliente não encontrada: {client_dir}")
        sys.exit(1)

    erros = []
    avisos = []
    info_resumo = []

    # 1. Verificar PDFs / PNGs de Referência (Capa e Convite)
    ref_capa_pdf = find_first(client_dir, [
        "*capa*.pdf", "*Capa*.pdf", "capa/*referencia*.pdf", "capa/*.pdf"
    ])
    ref_capa_png = find_first(client_dir, [
        "*capa*.png", "*Capa*.png", "capa/*referencia*.png"
    ])
    if not ref_capa_pdf and not ref_capa_png:
        erros.append(
            "Falta o arquivo de referência da CAPA (`referencia capa.pdf` e/ou `referencia capa.png`)."
        )
    else:
        info_resumo.append(f"Referência da Capa: {ref_capa_pdf + ref_capa_png}")
        if not ref_capa_pdf:
            avisos.append("Apenas PNG da capa encontrado (sem PDF da capa).")

    ref_conv_pdf = find_first(client_dir, [
        "*convite*.pdf", "*Convite*.pdf", "*exemplo*.pdf", "convite/*.pdf"
    ])
    ref_conv_png = find_first(client_dir, [
        "*convite*.png", "*Convite*.png", "*exemplo*.png", "convite/*referencia*.png"
    ])
    if not ref_conv_pdf and not ref_conv_png:
        erros.append(
            "Falta o arquivo de referência do CONVITE (`referencia convite.pdf` e/ou `referencia convite.png`)."
        )
    else:
        info_resumo.append(f"Referência do Convite: {ref_conv_pdf + ref_conv_png}")
        if not ref_conv_pdf:
            erros.append(
                "Falta o PDF vetorial do convite (`referencia convite.pdf`), necessário para extrair fontes .ttf, coordenadas e vetores SVG."
            )

    # 1.9 Auto-normalizar subpastas caso tenham sido enviadas como "Capa <Nome>/" ou "Convite <Nome>/"
    capa_dir = os.path.join(client_dir, "capa")
    convite_dir = os.path.join(client_dir, "convite")
    if not os.path.isdir(capa_dir):
        alt_capa = [d for d in glob.glob(os.path.join(client_dir, "*")) if os.path.isdir(d) and "capa" in os.path.basename(d).lower()]
        if alt_capa:
            os.rename(alt_capa[0], capa_dir)
            info_resumo.append(f"Pasta normalizada automaticamente: `{os.path.basename(alt_capa[0])}/` -> `capa/`")
            for f in glob.glob(os.path.join(capa_dir, "*")):
                b = os.path.basename(f)
                if b.lower() in ("fundo.png", "selo.png", "fitas.png") and b != b.lower():
                    os.rename(f, os.path.join(capa_dir, b.lower()))

    if not os.path.isdir(convite_dir):
        alt_conv = [d for d in glob.glob(os.path.join(client_dir, "*")) if os.path.isdir(d) and "convite" in os.path.basename(d).lower()]
        if alt_conv:
            os.rename(alt_conv[0], convite_dir)
            info_resumo.append(f"Pasta normalizada automaticamente: `{os.path.basename(alt_conv[0])}/` -> `convite/`")

    # 2. Verificar Assets Recortados (capa/ e convite/)
    if not os.path.isdir(capa_dir):
        erros.append("Pasta `capa/` não encontrada dentro da pasta do cliente.")
    else:
        fundo_capa = find_first(capa_dir, ["fundo*.png", "fundo*.jpg", "1*.png"])
        selo_capa = find_first(capa_dir, ["selo*.png", "*selo*.png"])
        if not fundo_capa:
            erros.append("Falta imagem de fundo da capa em `capa/` (`fundo.png` ou `fundo-capa.png`).")
        if not selo_capa:
            erros.append("Falta imagem do selo em `capa/selo.png`.")
        info_resumo.append(f"Assets em capa/: {[os.path.basename(p) for p in glob.glob(os.path.join(capa_dir, '*'))]}")

    if not os.path.isdir(convite_dir):
        erros.append("Pasta `convite/` não encontrada dentro da pasta do cliente.")
    else:
        conv_assets = [
            os.path.basename(p)
            for p in sorted(glob.glob(os.path.join(convite_dir, "*")))
            if not p.lower().endswith((".txt", ".pdf"))
        ]
        if len(conv_assets) < 3:
            erros.append(f"Pasta `convite/` possui poucos assets recortados ({len(conv_assets)} encontrados).")
        else:
            info_resumo.append(f"Assets em convite/ ({len(conv_assets)} arquivos): {conv_assets}")

    # 3. Verificar Arquivo(s) de Informações (.txt)
    txt_files = []
    for pat in ["*.txt", "capa/*.txt", "convite/*.txt"]:
        txt_files.extend(sorted(glob.glob(os.path.join(client_dir, pat))))
    txt_files = list(dict.fromkeys(txt_files))

    if not txt_files:
        erros.append(
            "Nenhum arquivo `informacoes.txt` encontrado (aceito na raiz `clientes/<slug>/informacoes.txt` ou separado em `capa/informacoes.txt` + `convite/informacoes.txt`)."
        )
    else:
        info_resumo.append(f"Arquivo(s) de informações encontrados: {txt_files}")
        combined_txt = ""
        for tf in txt_files:
            with open(tf, "r", encoding="utf-8", errors="replace") as f:
                combined_txt += "\n" + f.read()

        low = combined_txt.lower()

        # 3a. Cores Hexadecimais e Fontes
        hex_colors = re.findall(r"#[0-9a-fA-F]{6}\b", combined_txt)
        if not hex_colors:
            erros.append("Faltam os códigos hexadecimais das cores (`#XXXXXX`) no arquivo `informacoes.txt`.")
        else:
            info_resumo.append(f"Cores Hex detectadas: {list(dict.fromkeys(hex_colors))}")

        if not any(k in low for k in ["fonte", "font", "peristiwa", "seasons", "quicksand", "glacial", "spartan", "allura", "safira", "fiona", "asmelina"]):
            erros.append("Faltam os nomes das fontes do Canva no arquivo `informacoes.txt`.")

        # 3b. Links do Google Maps
        maps_links = re.findall(r"https?://(?:maps\.app\.goo\.gl|goo\.gl/maps|(?:www\.)?google\.com/maps)[^\s\"')>]+", combined_txt)
        if not maps_links:
            erros.append("Falta(m) o(s) link(s) do Google Maps das solenidades no arquivo `informacoes.txt`.")
        else:
            info_resumo.append(f"Links do Google Maps ({len(maps_links)}): {maps_links}")

        # 3c. Link ou Número de WhatsApp para Confirmação de Presença (RSVP)
        wa_links = re.findall(r"https?://(?:wa\.me|api\.whatsapp\.com)[^\s\"')>]+", combined_txt)
        # Look for phone numbers (10 to 13 digits, optionally formatted)
        phone_matches = re.findall(r"(?:\+?55\s*)?(?:\(?\d{2}\)?\s*)?9?\d{4}[-\s]?\d{4}\b", combined_txt)
        if not wa_links and not phone_matches:
            erros.append("Falta o número de WhatsApp (com DDD) ou link `wa.me` para confirmação de presença (RSVP) no `informacoes.txt`.")
        else:
            info_resumo.append(f"Contato/RSVP detectado: links={wa_links} telefones={phone_matches}")

        # 3d. Dados de PIX / Convite Individual (ou indicação explícita de ausência)
        has_pix_info = any(k in low for k in ["pix", "individual", "r$", "senha", "sem pix", "não possui pix", "nao possui pix"])
        if not has_pix_info:
            erros.append(
                "Faltam os dados de PIX / Valor do Convite Individual / Data limite no `informacoes.txt` (ou escreva explicitamente `SEM PIX` caso não haja venda de convite individual)."
            )

        # 3e. Minutagem da música (se não tiver explícita, assume 00:00)
        time_match = re.search(r"\b(\d{1,2}:\d{2})\b", combined_txt)
        # Filter out ceremony hours like 18:30, 19:00, 20:00, 21:00, 22:00
        music_times = [
            m for m in re.findall(r"(?:minutagem|iniciar|come[cç]ar|corte|cortar|m[uú]sica|som)[^.\n]{0,40}?(\d{1,2}:\d{2}|\d+\s*s(?:egundos)?)", low)
        ]
        if music_times:
            info_resumo.append(f"Minutagem inicial da música solicitada: {music_times[0]} (cortar via ffmpeg)")
        else:
            info_resumo.append("Minutagem inicial da música: 00:00 (padrão implícito — sem corte)")

    # 4. Verificar Áudio Principal (Opcional)
    mp3_main = find_first(client_dir, ["som-de-fundo.mp3", "musicas/som-de-fundo.mp3", "*.mp3"])
    if mp3_main:
        info_resumo.append(f"Áudio(s) encontrado(s) na pasta: {[os.path.basename(p) for p in mp3_main]}")
    else:
        avisos.append("Arquivo `som-de-fundo.mp3` não encontrado (opcional — convite ficará sem música de fundo ou aguardando envio).")

    # Relatório Final
    print("=" * 72)
    print(f"🔍 AUDITORIA DE PRÉ-VOO — CLIENTE: {client_dir}")
    print("=" * 72)
    for item in info_resumo:
        print(f"  ✅ {item}")
    for av in avisos:
        print(f"  ⚠️  {av}")

    if erros:
        print("\n" + "!" * 72)
        print("⛔ BLOQUEADO NO CHECKLIST ESTRITO DE PRÉ-VOO!")
        print("A geração do convite foi interrompida porque faltam os seguintes itens obrigatórios:")
        for i, err in enumerate(erros, 1):
            print(f"  {i}. ❌ {err}")
        print("\n💡 Dica: Utilize o arquivo `TEMPLATE_INFORMACOES.txt` na raiz do projeto para preencher todos os campos obrigatórios.")
        print("!" * 72)
        sys.exit(1)

    print("\n✅ PRÉ-VOO APROVADO COM 100% DOS REQUISITOS OBRIGATÓRIOS!")
    sys.exit(0)


if __name__ == "__main__":
    main()
