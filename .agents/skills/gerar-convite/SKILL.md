---
name: gerar-convite
description: >-
  Fluxo completo e automatizado em 2 fases para validar, extrair coordenadas/fontes/vetores de PDFs de referência,
  construir convites de formatura interativos 100% fiéis à referência (palco proporcional cqw), validar lado a lado
  no Chrome, publicar preview e integrar na Central de Convites. Use esta skill sempre que o usuário pedir para criar,
  gerar ou refazer o convite de um cliente em `clientes/<slug>/`.
---

# Skill: Gerar Convite 100% Fiel à Referência (`gerar-convite`)

Esta skill automatiza a criação de convites de luxo no repositório **Denyse Convites** garantindo **100% de fidelidade visual e posicional** aos PDFs/PNGs de referência e impedindo que detalhes esquecidos passem despercebidos.

Sempre siga rigorosamente as regras gerais do repositório em [PADROES_E_REGRAS.md](../../../PADROES_E_REGRAS.md) e a referência técnica em [ARQUITETURA_PALCO_CQW.md](./references/ARQUITETURA_PALCO_CQW.md).

---

## 🛑 Etapa 0: Checklist Estrito Bloqueante de Pré-Voo (Obrigatório Antes de Tudo)

Antes de extrair qualquer dado ou escrever qualquer linha de HTML, execute o script bloqueante de pré-voo na pasta do cliente:

```bash
python3 .agents/skills/gerar-convite/scripts/pre_voo.py clientes/<slug>
```

### Como agir com o resultado do `pre_voo.py`:
- **Se o script retornar código `1` (`BLOQUEADO NO CHECKLIST ESTRITO DE PRÉ-VOO`)**:
  - **PARE IMEDIATAMENTE.** Não gere o convite nem tente adivinhar links ou informações ausentes.
  - Apresente ao usuário a lista exata dos itens obrigatórios faltantes reportados pelo script e indique o arquivo [TEMPLATE_INFORMACOES.txt](../../../TEMPLATE_INFORMACOES.txt) na raiz do projeto para preenchimento.
- **Regras do Checklist Bloqueante**:
  1. **Arquivos de Referência e Assets**: Exige PDF/PNG de referência da Capa e PDF vetorial de referência do Convite, além das pastas `capa/` (`fundo.png` + `selo.png`) e `convite/` (assets recortados).
  2. **Arquivo(s) de Informações**: Aceita tanto um único `clientes/<slug>/informacoes.txt` quanto arquivos separados (`capa/informacoes.txt` + `convite/informacoes.txt`).
  3. **Links Clicáveis Obrigatórios**: Link(s) do Google Maps de cada solenidade + Número de WhatsApp (ou link `wa.me`) para confirmação de presença (RSVP).
  4. **PIX / Convite Individual**: Valor do convite individual, data limite e chave PIX — ou indicação explícita `SEM PIX` caso o convite não tenha venda de senha.
  5. **Cores e Fontes**: Códigos hexadecimais (`#XXXXXX`) e nomes das fontes utilizadas no Canva.
  6. **Música (`som-de-fundo.mp3`) e Minutagem**: O arquivo `som-de-fundo.mp3` é **opcional**. Se não houver minutagem explícita no `informacoes.txt`, o padrão implícito é iniciar em `00:00`.

---

## 🎨 Fase 1: Extração, Construção (`cqw`), Comparativo Visual e Preview Mobile (Com Pausa)

Uma vez aprovado no `pre_voo.py`, execute a **Fase 1** completa e **pelo menos uma rodada de verificação visual lado a lado**:

### Passo 1.1 — Extrair Coordenadas, Fontes `.ttf` e Vetores SVG do PDF
Execute o extrator apontando para uma pasta temporária `scratch`:

```bash
python3 .agents/skills/gerar-convite/scripts/extrair_pdf.py clientes/<slug> <pasta_scratch>
```

1. Leia o arquivo `<pasta_scratch>/relatorio_extracao.txt` gerado.
2. Visualize a imagem `<pasta_scratch>/font_test.png` com a ferramenta `read_file` para verificar quais fontes embarcadas no PDF correspondem a cada tipografia do convite e confirmar que todos os acentos em português (`Ã, Ç, Õ, É, Ó, á, é, í, ó, ú`) renderizam perfeitamente. Copie as fontes `.ttf`/`.otf` necessárias para `clientes/<slug>/fontes/`.
3. Caso o convite possua ícones vetoriais desenhados no PDF (como a mão clicando nos botões ou garrafa/taça brindando no Open Bar), extraia os elementos `<path .../>` exatos de `<pasta_scratch>/convite_vec.svg` para embuti-los inline no HTML.

### Passo 1.2 — Preparar Áudios (`ffmpeg`), `og-image.jpg` e `favicon.png`
Execute o preparador de mídia (passando `--start-time MM:SS` se o `informacoes.txt` especificar corte inicial na música, ou omitindo para `00:00`):

```bash
python3 .agents/skills/gerar-convite/scripts/preparar_midia.py clientes/<slug> --start-time 00:00
```

- Este script copia automaticamente `efeito-abertura.mp3` e `efeito-polaroid.mp3` do repositório se não estiverem na pasta, corta `som-de-fundo.mp3` via `ffmpeg` se necessário (compatibilidade total com iOS/Safari), e gera `og-image.jpg` (`1200 × 630`) e `favicon.png` (`128 × 128`).

### Passo 1.3 — Construir `clientes/<slug>/index.html` com Palco Proporcional (`cqw`)
Construa `clientes/<slug>/index.html` seguindo [ARQUITETURA_PALCO_CQW.md](./references/ARQUITETURA_PALCO_CQW.md):
- **Capa (`1080 × 2220`)**: Aba esquerda e direita em 3D (`capa-folio-left` / `capa-folio-right`) divididas na linha vertical dourada da arte, fitas douradas (se houver), selo de cera interativo com quebra em duas metades e texto curvo `"Clique no selo"` em SVG `<textPath>`.
- **Convite (`808 × 8000`)**: Palco proporcional `aspect-ratio: 808 / 8000; container-type: inline-size` posicionando cada foto, arabesco, cartão de solenidade, contagem regressiva, agradecimentos, avatar 3D / vídeo `.mp4`, Open Food/Bar, pílulas de pagamento/PIX/traje, botão metálico de RSVP e galeria final exatamente nas coordenadas percentuais extraídas.
- **Atenção aos caminhos de áudio**: Os arquivos `som-de-fundo.mp3`, `efeito-abertura.mp3` e `efeito-polaroid.mp3` ficam na raiz de `clientes/<slug>/` (`src="./som-de-fundo.mp3?v=1"`).

### Passo 1.4 — Comparativo Lado a Lado no Chrome e Ajustes Finos
Renderize o convite em Headless Chrome (2x Retina) lado a lado com a referência original:

```bash
python3 .agents/skills/gerar-convite/scripts/comparar_render.py clientes/<slug> <pasta_scratch>
```

1. Inspecione visualmente **todas** as imagens geradas (`compare_capa.jpg` e `compare_convite_1.jpg` a `4.jpg`) usando `read_file`.
2. Se houver qualquer diferença de posição, tamanho de fonte, cor, recorte de foto ou sobreposição entre a esquerda (Referência) e a direita (HTML Renderizado), ajuste o CSS em `clientes/<slug>/index.html` e rode `comparar_render.py` novamente até que ambos os lados fiquem **100% indistinguíveis**.

### Passo 1.5 — Preview na Vercel e Pausa Obrigatória para Aprovação
1. **NÃO apague os PDFs/PNGs/TXTs de referência ainda** e **NÃO faça commit na Central de Convites ainda**.
2. Caso a rota limpa `/<slug>` e `/<dr-ou-dra-slug>` ainda não estejam no `vercel.json` / `server.js`, adicione o mapeamento de rota para que o preview funcione.
3. Publique o preview na Vercel (`vercel deploy --prod --yes`) para que o usuário possa testar diretamente no celular.
4. Copie as imagens comparativas (`compare_capa.jpg`, `compare_convite_1..4.jpg`) para o diretório de artefatos da conversa, apresente o comparativo visual lado a lado + o link de teste ao usuário e **AGUARDE O "OK" / APROVAÇÃO DO USUÁRIO** antes de iniciar a Fase 2.

---

## 🚀 Fase 2: Limpeza Pós-Aprovação, Integração na Central e Commits Atômicos

Execute esta fase **SOMENTE APÓS** o usuário aprovar o convite gerado na Fase 1:

### Passo 2.1 — Limpar Arquivos Temporários de Referência e Auditar Assets
Execute o script de finalização (passando `--remove-asset convite/X.png` para qualquer imagem de divisória/card que tenha sido reconstruída em HTML/CSS puro):

```bash
python3 .agents/skills/gerar-convite/scripts/finalizar_cliente.py clientes/<slug>
```

### Passo 2.2 — Integrar nos 5 Pontos Obrigatórios da Central de Convites
Conforme a Seção 2 de [PADROES_E_REGRAS.md](../../../PADROES_E_REGRAS.md), integre o novo cliente em:
1. **Galeria Masonry (`index.html` raiz)** (`<article class="masonry-card" ...>`)
2. **Carrossel Moderno (`index.html` raiz)** (`<article class="carousel-item-card" ...>` + indicador em `#carousel-dots`)
3. **Visualização em Lista Luxuosa (`index.html` raiz)** (`<article class="list-card" ...>`)
4. **Rotas (`vercel.json` e `server.js`)** (garantindo tanto `/<slug>` quanto `/dr-<slug>` ou `/dra-<slug>`)
5. **Documentação (`README.md`)** (seção `Projetos Disponíveis` e `Execução e Testes Locais`)

### Passo 2.3 — Commits Atômicos (Gitmoji + Conventional Commits) e Deploy Final
Realize os commits de forma estritamente atômica e separada (nunca agrupe tudo em um único commit):
1. **Commit 1 (Convite do Cliente)**:
   - `git add clientes/<slug>`
   - `git commit -m ":sparkles: feat(<slug>): implementa convite interativo 100% fiel a referencia"`
2. **Commit 2 (Central de Convites e Rotas)**:
   - `git add index.html vercel.json server.js`
   - `git commit -m ":sparkles: feat(central): integra <Nome do Cliente> na galeria, carrossel, lista e rotas"`
3. **Commit 3 (Documentação)**:
   - `git add README.md`
   - `git commit -m ":memo: docs(readme): documenta convite e rota de <Nome do Cliente>"`
4. Faça `git push origin main`, execute `vercel deploy --prod --yes` e valide o status `HTTP 200` na URL limpa, na URL com prefixo e nos principais assets.
