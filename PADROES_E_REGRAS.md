# 📜 Diretrizes e Padrões de Desenvolvimento — Denyse Convites

Este documento consolida os padrões oficiais da equipe para desenvolvimento, deploy, organização de arquivos e integração de novos convites no repositório.

---

## 1. 🧹 Padrão para Apagar Arquivos Obsoletos / Lixo

Antes de finalizar qualquer convite ou rodar commits de entrega:

1. **Remover arquivos de referência e rascunho**:
   - `convite-completo-exemplo.pdf`
   - `convite-completo-exemplo.png`
   - `cores e textos.txt`, `anotacoes.txt`, etc.
   - Screenshots temporários ou testes em `/tmp/`
2. **Eliminar assets gráficos substituídos por código**:
   - Sempre que um componente visual (cards de trajes, ingressos, open bar, molduras simples, fundos de texto) for reconstruído em **HTML/CSS puro**, a imagem PNG correspondente **deve ser apagada** da pasta `convite/`.
3. **Consolidação de fontes**:
   - Manter na pasta `fontes/` apenas os arquivos `.ttf` / `.otf` estritamente necessários e únicos. Fontes redundantes ou que possam ser substituídas por uma já carregada devem ser removidas para acelerar o carregamento.
4. **Otimização de imagens**:
   - Re-salvar/otimizar PNGs mantendo qualidade Retina (resolução adequada, tipicamente máx. `1080px` de largura), reduzindo o peso do pacote em ~50% sem perda visual.

---

## 2. 🏛️ Padrão para Adicionar na Central de Convites

Sempre que um novo convite for finalizado, ele **deve** ser integrado nos 5 pontos do projeto:

1. **Galeria Masonry (`index.html`)**:
   - Adicionar o card `<article class="masonry-card" onclick="openProject('slug-do-cliente', event)">` com:
     - Imagem `og-image.jpg` do cliente.
     - Selo oficial flutuante (`capa/selo.png`).
     - Título com grau e nome (ex: `Dr. Rodrigo Almeida`).
     - Curso, data do evento, descrição e tags de recursos interativos (`card-tag`).
     - Rota e botão "Acessar Convite".
2. **Carrossel Moderno (`index.html`)**:
   - Adicionar `<article class="carousel-item-card" onclick="openProject('slug-do-cliente', event)">` dentro de `#carousel-track`.
   - Adicionar o respectivo indicador `<button type="button" class="carousel-dot" onclick="goToCarouselIndex(N)" title="...">` em `#carousel-dots`.
3. **Visualização em Lista Luxuosa (`index.html`)**:
   - Adicionar `<article class="list-card" onclick="openProject('slug-do-cliente', event)">` dentro de `#list-container`.
   - Incluir miniatura com selo sobreposto (`list-thumb-wrapper`), metadados acadêmicos (`list-content`), tags de diferenciais e botão CTA com rota.
4. **Rotas e Servidores**:
   - Conferir se a rota limpa está mapeada em `vercel.json` (se necessário).
   - Adicionar a rota amigável em `server.js` (para testes locais em `node server.js`).
5. **Script de Base Obrigatório no Convite**:
   - Todo novo convite **deve obrigatoriamente** incluir no `<head>` do seu `index.html` o script de resolução dinâmica universal de base:
     ```html
     <!-- Resolução dinâmica universal para file://, servidores locais e Vercel (cleanUrls sem barra final) -->
     <script>
       (function () {
         if (window.location.protocol !== 'file:') {
           const path = window.location.pathname.replace(/\/index\.html$/, '');
           if (path && path !== '/') {
             const baseHref = path.endsWith('/') ? path : path + '/';
             const base = document.createElement('base');
             base.href = baseHref;
             document.head.prepend(base);
           }
         }
       })();
     </script>
     ```
     *Sem essa tag, URLs limpas na Vercel (ex: `/rodrigo-almeida`) tentarão carregar assets relativos (`./convite/...`, `./som-de-fundo.mp3`) na raiz do domínio, quebrando imagens e áudio. O script funciona tanto para a rota limpa, rota com barra final, ou rota legada sem necessidade de alterar o código do convite.*
6. **Documentação (`README.md`)**:
   - Adicionar a seção detalhada do cliente sob `## 🏛️ Projetos Disponíveis` listando rota, favicon, banner OG, arquitetura técnica e recursos interativos.
   - Adicionar o link local na seção `Execução e Testes Locais`.

---

## 3. 📦 Padrão para Commitar — Commits Atômicos e Granularidade

Seguir rigorosamente o princípio de **Commits Atômicos** aliado ao padrão **Gitmoji + Conventional Commits**.

### 🎯 Princípio da Atomicidade (Single Responsibility)
- **Um commit = Uma única unidade lógica de trabalho independente**.
- **NUNCA** agrupar tarefas de naturezas diferentes em um único commit. 
- **Regra de Ouro do "E"**: Se a mensagem do commit precisa usar conjunções como *"adiciona X e integra Y e atualiza regras Z"*, o commit **está grande demais e deve ser dividido em commits menores**.
- **Benefícios**:
  - Permite fazer `git revert` de um recurso problemático sem desfazer outras melhorias.
  - Facilita revisão e entendimento do histórico no GitHub.
  - Reduz drasticamente o risco de conflitos de merge e regressões.

### 📋 Divisão Obrigatória de Commits para Novos Clientes
Ao desenvolver e publicar um novo cliente, realizar a entrega em commits separados e sequenciais:

1. **Commit do Convite**:
   - Apenas os arquivos da pasta do cliente (`clientes/<nome-do-cliente>/*`).
   - Exemplo: `:sparkles: feat(rodrigo-almeida): implementa convite interativo com abertura 3D e seções completas`
2. **Commit da Central de Convites**:
   - Apenas as alterações no `index.html` raiz (Galeria, Carrossel e Lista).
   - Exemplo: `:sparkles: feat(central): integra Rodrigo Almeida na galeria, carrossel e lista`
3. **Commit de Limpeza (quando aplicável)**:
   - Apenas a remoção de arquivos obsoletos/lixo.
   - Exemplo: `:fire: chore(rodrigo-almeida): remove arquivos temporários de rascunho e referências pdf`
4. **Commit de Correção (quando aplicável)**:
   - Apenas o fix pontual.
   - Exemplo: `:bug: fix(rodrigo-almeida): corrige resolução de assets relativos e áudio na Vercel`
5. **Commit de Documentação / Regras**:
   - Apenas arquivos de documentação (`README.md`, `PADROES_E_REGRAS.md`).
   - Exemplo: `:memo: docs: atualiza README e diretrizes com padrão de commits atômicos`

### 🏷️ Tabela de Emojis e Tipos Comuns
- `:sparkles: feat(<escopo>):` — Novo convite, funcionalidade interativa ou novo recurso.
- `:bug: fix(<escopo>):` — Correção de bugs, rotas, caminhos de assets ou reprodução de áudio.
- `:recycle: refactor(<escopo>):` — Reconstrução de imagem em HTML/CSS puro, unificação de fontes.
- `:art: style(<escopo>):` — Ajustes visuais, margens, cores, sombras e tipografia.
- `:fire: chore(<escopo>):` — Limpeza de arquivos obsoletos, lixo e rascunhos.
- `:memo: docs:` — Atualizações de documentação, README e regras.
- `:rocket: deploy:` — Ajustes específicos de build e deploy na Vercel.

### 🔍 Checklist Pré-Commit
1. Rodar `git status` para inspecionar exatamente os arquivos alterados.
2. Usar `git add <arquivo_especifico>` ou `git add <pasta_especifica>` — **evitar** `git add -A` ou `git add .` às cegas.
3. Formular mensagem objetiva no padrão `:emoji: tipo(escopo): descrição concisa em português`.
4. Testar localmente antes de comitar.
5. `git push origin main`.

---

## 4. 📁 Padrão de Organização de Pastas e Estrutura dos Clientes

Todas as pastas dos clientes ficam centralizadas no diretório `clientes/`. Cada cliente **deve seguir rigorosamente** a mesma árvore hierárquica e nomenclatura de arquivos para garantir padronização, manutenibilidade e carregamento otimizado:

```
clientes/nome-do-cliente/
├── capa/
│   ├── fundo-capa.png          # Foto/arte de fundo do envelope ou dobra (1080x2220 ou proporcional)
│   └── selo.png                # Selo de cera ou brasão em alta resolução (PNG transparente)
├── convite/
│   ├── 1-enfeite-topo.png      # Assets numerados na ordem exata de exibição vertical
│   ├── 2-foto-inicial.png
│   ├── 3-divisoria-dourada.png
│   └── ...                     # Apenas assets gráficos estritamente necessários (sem lixo)
├── fontes/
│   ├── NomeFonte1.ttf          # Fontes personalizadas exclusivas do convite
│   └── NomeFonte2.otf          # (Manter apenas fontes únicas, aproveitando fontes de CDN como Quicksand)
├── efeito-polaroid.mp3          # Efeito sonoro foley tátil (se houver galeria/polaroids)
├── som-de-fundo.mp3            # Trilha sonora oficial do convite em loop
├── favicon.png                 # Ícone de aba do navegador (32x32 ou 64x64)
├── og-image.jpg                # Banner Open Graph para WhatsApp e Central (1200x630)
└── index.html                  # Arquivo único com HTML, CSS consolidado e JS interativo
```

### 🏷️ Nomenclatura e Convenções:
- **Kebab-case sem prefixos de título na pasta**: O nome da pasta dentro de `clientes/` é sempre minúsculo com hífens e **sem prefixos de títulos honoríficos** (ex: `clientes/rodrigo-almeida`, `clientes/allana-maceno`, `clientes/amanda-sousa`). Títulos como "Dr." ou "Dra." são aplicados apenas no título textual do convite e metadados.
- **Assets ordenados**: Imagens dentro de `convite/` devem começar com índice numérico (`1-topo.png`, `2-foto.png`, etc.) indicando sua ordem visual de cima para baixo.
- **Raiz do convite**: `som-de-fundo.mp3`, `og-image.jpg`, `favicon.png` e `index.html` sempre na raiz da pasta do cliente (`clientes/<nome-do-cliente>/`).

---

## 5. 📸 Padrão Polaroid Interativo (Modal Zoom + Efeito Foley Tátil)

Sempre que um convite contiver fotos em estilo **Polaroid** (agradecimentos, família, memórias ou ensaio), **é obrigatório** implementar o comportamento de clique para visualização imersiva ampliada:

### 🌟 Componentes Obrigatórios:
1. **Feedback Visual de Toque**:
   - `cursor: pointer` e sutil elevação com escala (`transform: scale(1.03) rotate(...)`).
   - Ícone ou dica sutil de toque ("Toque para ampliar" ou ícone de lente).
2. **Efeito Sonoro Foley Tátil (`efeito-polaroid.mp3`)**:
   - Som suave e realista de manuseio de papel/fotografia instantânea ao clicar no Polaroid.
   - Volume calibrado (~`0.45` a `0.6`) para não sobrepor a trilha sonora principal.
3. **Modal / Lightbox Cinematográfico**:
   - Overlay escuro translúcido com `backdrop-filter: blur(16px)` e fade suave.
   - O Polaroid se expande ao centro da tela com rotação natural e moldura clássica de Polaroid.
   - Botão de fechar elegante (`✕`) no topo + fechamento ao clicar fora do modal ou pressionar `Esc`.
   - Bloqueio suave do scroll do body enquanto o modal estiver aberto.

---

## 6. ⚡ Padrão Anti-Cache & Cache-Busting (Garantia de Atualização Imediata em Celulares)

Dispositivos móveis (especialmente navegadores iOS/Safari e Android/Chrome) costumam manter arquivos de áudio, estilos e o próprio HTML em cache agressivo para economizar dados móveis. Para garantir que clientes e convidados sempre visualizem as alterações e ouçam atualizações imediatamente sem intervenção manual, **é obrigatório** seguir as seguintes práticas:

### 1. Meta Tags Anti-Cache no `<head>` do HTML
Todo arquivo `index.html` (tanto da Central quanto dos convites individuais) deve conter as diretivas no cabeçalho:
```html
<!-- Cache Control (Garante sempre o carregamento imediato da versão mais recente nos celulares) -->
<meta http-equiv="Cache-Control" content="no-cache, no-store, must-revalidate">
<meta http-equiv="Pragma" content="no-cache">
<meta http-equiv="Expires" content="0">
```

### 2. Cache-Busting por Query String em Mídias e Assets Atualizados
Sempre que um áudio, vídeo ou imagem existente for substituído ou ajustado (ex: corte de música, nova foto ou vídeo de avatar), incremente uma query string de versão no `src`:
- Áudio: `<audio id="bg-music" src="./som-de-fundo.mp3?v=2" preload="auto" loop></audio>`
- Vídeo: `<video src="./convite/animacao.mp4?v=2" ...></video>`
- Imagens críticas: `<img src="./convite/foto.png?v=2" ...>`

> [!TIP]
> Caso o cliente precise verificar um ajuste em tempo real antes de qualquer propagação, envie o link no WhatsApp com parâmetro no final (ex: `https://denyse-convites.vercel.app/slug-do-cliente/?v=2`). O navegador trata como URL inédita e não utiliza cache antigo.

### 3. Regra de Ouro para Trilha Sonora e Minutagem Inicial (Compatibilidade Total com iOS/Safari)
> [!IMPORTANT]
> **Nunca confie em `audio.currentTime = X` via JavaScript para definir ponto de partida da música.**  
> O WebKit do iOS (iPhone/iPad) bloqueia ou descarta buscas (`seek`) em elementos `<audio>` até que o arquivo seja transmitido pelo usuário, e frequentemente reseta a reprodução para `0:00`.  
> **Solução obrigatória:** Sempre que o cliente pedir para a música começar em determinado tempo (ex: no refrão aos 15 segundos), **corte o arquivo `.mp3` fisicamente na fonte usando `ffmpeg -ss <tempo> -i ...`**. Dessa forma, o segundo `0:00` do arquivo já é o refrão desejado, funcionando com 100% de estabilidade e sem delay em qualquer iPhone, Android ou Desktop.

---

## 7. 🚀 Padrão para Atualizar a Vercel

O projeto possui integração contínua (CI/CD) direta com o repositório GitHub via branch `main`:

1. **Deploy Automático por Push**:
   - Todo `git push origin main` dispara automaticamente o build e deploy em produção na Vercel:
     ```bash
     git push origin main
     ```
2. **Deploy Manual / Homologação via Vercel CLI (Opcional)**:
   - Se houver necessidade de disparar ou inspecionar via linha de comando:
     ```bash
     vercel --prod
     ```
3. **Verificação pós-deploy**:
   - Acessar `https://denyse-convites.vercel.app/<slug-do-cliente>`
   - Validar abertura do envelope, trilha sonora / efeitos, responsividade mobile e links de RSVP/Maps/PIX.
