#!/usr/bin/env python3
"""
Higienizador e Validador Final de Fase 2 (finalizar_cliente.py)
DEVE SER EXECUTADO APENAS NA FASE 2 (após aprovação visual do usuário).
1. Remove arquivos temporários de referência e rascunho da pasta do cliente:
   - `referencia capa.pdf`, `referencia capa.png`, `referencia convite.pdf`, `referencia convite.png`
   - `convite-completo-exemplo.pdf`, `convite-completo-exemplo.png`
   - `informacoes.txt`, `capa/informacoes.txt`, `convite/informacoes.txt`, `cores e textos.txt`
   - Quaisquer PNGs estruturais substituídos por HTML/CSS passados via `--remove-asset`
2. Audita o `index.html` do cliente garantindo que 100% dos caminhos relativos (`./...`)
   existam fisicamente no disco antes do commit.

Uso:
  python3 .agents/skills/gerar-convite/scripts/finalizar_cliente.py clientes/<slug> [--remove-asset convite/4.png]
"""
import os
import re
import sys
import glob
import argparse


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("client_dir", help="Pasta do cliente (ex: clientes/naiely-costa)")
    parser.add_argument("--remove-asset", action="append", default=[], help="Assets extras em convite/ substituídos por HTML/CSS (ex: convite/4.png)")
    args = parser.parse_args()

    client_dir = os.path.abspath(args.client_dir.rstrip("/"))
    index_html = os.path.join(client_dir, "index.html")
    if not os.path.isfile(index_html):
        print(f"❌ ERRO: {index_html} não encontrado!")
        sys.exit(1)

    # 1. Remover arquivos temporários de referência e textos
    temp_patterns = [
        "*.pdf", "capa/*.pdf", "convite/*.pdf",
        "*referencia*.png", "*Referencia*.png", "*exemplo*.png",
        "capa/*referencia*.png", "convite/*referencia*.png",
        "*.txt", "capa/*.txt", "convite/*.txt"
    ]
    removed = []
    for pat in temp_patterns:
        for f in glob.glob(os.path.join(client_dir, pat)):
            os.remove(f)
            removed.append(os.path.relpath(f, client_dir))

    for extra in args.remove_asset:
        extra_path = os.path.join(client_dir, extra) if not os.path.isabs(extra) else extra
        if os.path.isfile(extra_path):
            os.remove(extra_path)
            removed.append(os.path.relpath(extra_path, client_dir))

    print("=" * 72)
    print(f"🧹 LIMPEZA E AUDITORIA PÓS-APROVAÇÃO (FASE 2) — {os.path.basename(client_dir)}")
    print("=" * 72)
    if removed:
        print(f"🗑️  Arquivos de referência/rascunho removidos ({len(removed)}): {removed}")
    else:
        print("✅ Nenhum arquivo temporário de referência restando na pasta.")

    # 2. Auditar todos os assets referenciados no index.html
    with open(index_html, "r", encoding="utf-8") as f:
        html = f.read()

    refs = sorted(set(re.findall(r"(?:src|href|url)\s*(?:=|\()\s*[\"\x27](\./[^\"\x27?]+)", html)))
    missing = []
    print(f"\n🔗 Verificando {len(refs)} assets referenciados em index.html:")
    for r in refs:
        p = os.path.normpath(os.path.join(client_dir, r))
        exists = os.path.isfile(p)
        status = "✅ OK" if exists else "❌ AUSENTE"
        print(f"  {status} -> {r}")
        if not exists:
            missing.append(r)

    if missing:
        print(f"\n❌ ERRO CRÍTICO: Assets referenciados no HTML não existem no disco: {missing}")
        sys.exit(1)

    print("\n✅ AUDITORIA DE FASE 2 CONCLUÍDA COM 100% DE INTEGRIDADE!")


if __name__ == "__main__":
    main()
