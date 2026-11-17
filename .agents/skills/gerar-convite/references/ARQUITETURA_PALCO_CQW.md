# Arquitetura de Palco Proporcional (`cqw`) — Capa (`1080 × 2220`) e Convite (`808 × 8000`)

Este documento detalha a arquitetura técnica obrigatória para garantir **100% de fidelidade posicional e tipográfica** aos PDFs/PNGs de referência exportados do Canva. 참조 de implementações:
- [clientes/naiely-costa/index.html](../../../clientes/naiely-costa/index.html)
- [clientes/rodrigo-almeida/index.html](../../../clientes/rodrigo-almeida/index.html)

---

## 1. Por Que Usar Palco Proporcional (`aspect-ratio` + `container-type: inline-size`)?

Layouts empilhados genéricos (`display: flex; flex-direction: column`) alteram quebras de linha, distâncias entre fotos e sobreposições conforme a largura da tela do celular.
Com o **Palco Proporcional por Coordenadas (`cqw`)**:
- **Capa (`#envelope-screen .capa-stage`)**: `aspect-ratio: 1080 / 2220; container-type: inline-size;`
- **Convite Principal (`#invite-stage`)**: `aspect-ratio: 808 / 8000; container-type: inline-size; max-width: 500px; width: 100%;`
- Todos os elementos filhos usam `position: absolute` com `left: X%`, `top: Y%`, `width: W%`, `height: H%` e `font-size: Zcqw`.
- Assim, o convite se comporta como um canvas vetorial interativo: idêntico ao PDF em qualquer iPhone, Android ou Desktop.

---

## 2. Armadilhas Comuns na Extração de PDFs do Canva (e Como Evitar)

### A. Fontes Demo com Acentos Quebrados (`Fontspring DEMO`)
- Versões gratuitas/DEMO da fonte `The Seasons` substituem caracteres acentuados (`Ã`, `Ç`, `Õ`, `ó`, `é`) por folhas ou glifos vazios.
- **Regra**: Sempre extrair as fontes `.ttf` embarcadas diretamente do PDF do cliente via `extrair_pdf.py` (`mutool extract`) e inspecionar visualmente a imagem `font_test.png` gerada pelo script antes de copiar para `clientes/<slug>/fontes/`.

### B. Bounding Box do XML do PDF vs. PNG Recortado Exportado
- No XML do PDF (`pdftohtml -xml`), uma foto com fundo removido no Canva pode ter um quadro grande com margem transparente (ex: `left=-31%, w=163%`), mas o arquivo PNG salvo em `convite/` já vem recortado apenas na área visível!
- **Regra**: Compare o bounding box não-branco da seção diretamente na imagem `referencia convite.png` (`808 × 8000`) com a proporção (`width / height`) do PNG recortado em `convite/`.

### C. Efeito "Splice / Contorno Duplo" em Textos do Canva
- Quando o relatório do `extrair_pdf.py` mostrar o mesmo texto duplicado na mesma coordenada com duas fontes/camadas (ex: `CONVITE INDIVIDUAL` ou `Food` / `Bar`), significa que no Canva há um contorno (`-webkit-text-stroke` ou `text-shadow` sólido) combinado com preenchimento!
- Se aplicar `-webkit-text-stroke` em um título pai que contenha um `<span class="gold-inline">`, lembre-se de sobrescrever `-webkit-text-stroke` no `.gold-inline` com a cor dourada (`#c49138`) para não criar borda escura ao redor do texto dourado.

### D. Ícones Vetoriais Originais (Mão de Clique e Taças/Garrafa)
- Nunca desenhe ícones genéricos aproximados se eles existirem no PDF de referência.
- O script `extrair_pdf.py` gera `convite_vec.svg` via `pdftocairo -svg`. Extraia os elementos `<path .../>` exatos dos ícones (como `.click-hand-badge` e `.cheers-badge`) e embuta-os diretamente no HTML com animação sutil.

---

## 3. Componentes Obrigatórios no `<head>` e no `<body>`

1. **Meta Tags Anti-Cache** (`Cache-Control`, `Pragma`, `Expires`).
2. **Meta Tags Open Graph / WhatsApp** apontando para `https://denyse-convites.vercel.app/<slug>/og-image.jpg?v=1`.
3. **Script Universal de `<base>`** no `<head>` (para funcionar em `file://`, servidor local e rotas limpas da Vercel sem barra final).
4. **Áudios na raiz do cliente**:
   - `./som-de-fundo.mp3?v=1`
   - `./efeito-abertura.mp3?v=1`
   - `./efeito-polaroid.mp3?v=1`
5. **Interatividade Obrigatória**:
   - Abertura 3D da capa ao clicar no selo (`#btn-open-seal`), com fratura do selo em duas metades, feixe laser dourado na linha de divisão e abertura das abas `capa-folio-left` e `capa-folio-right`.
   - Suporte ao parâmetro `?open=1` na URL para pular a capa instantaneamente durante capturas automatizadas no Chrome.
   - Modal Lightbox estilo Polaroid (`.polaroid-interactive`) com som foley tátil (`efeito-polaroid.mp3`) em todas as fotos de destaque e galeria.
   - Cópia da chave PIX em 1 clique com feedback visual (`#toast-pix`).
   - Contagem regressiva em tempo real apontando para a data/hora do evento no fuso `-03:00`.
