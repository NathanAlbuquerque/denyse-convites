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

Sempre que um novo convite for finalizado, ele **deve** ser integrado nos 4 pontos do projeto:

1. **Galeria Masonry (`index.html`)**:
   - Adicionar o card `<article class="masonry-card" onclick="openProject('slug-do-cliente', event)">` com:
     - Imagem `og-image.jpg` do cliente.
     - Selo oficial flutuante (`capa/selo.png`).
     - Título com grau e nome (ex: `Dr. Rodrigo Almeida`).
     - Curso, data do evento, descrição e tags de recursos interativos (`card-tag`).
     - Rota e botão "Acessar Convite".
2. **Carrossel 3D Rolling Gallery (`index.html`)**:
   - Adicionar o `<article class="carousel-card" data-index="N" onclick="handleCardClick(N, event)">` dentro de `#carousel-cylinder`.
   - Adicionar o respectivo indicador `<span class="dot-indicator" onclick="goToProject(N)" title="..."></span>` em `#carousel-dots`.
3. **Rotas e Servidores**:
   - Conferir se a rota limpa está mapeada em `vercel.json` (se necessário).
   - Adicionar a rota amigável em `server.js` (para testes locais em `node server.js`).
4. **Documentação (`README.md`)**:
   - Adicionar a seção detalhada do cliente sob `## 🏛️ Projetos Disponíveis` listando rota, favicon, banner OG, arquitetura técnica e recursos interativos.
   - Adicionar o link local na seção `Execução e Testes Locais`.

---

## 3. 📦 Padrão para Commitar

Seguir rigorosamente o padrão **Gitmoji + Conventional Commits**:

- **Formato**:
  ```
  :emoji: tipo: descrição clara em português
  ```
- **Tabela de Emojis e Tipos Comuns**:
  - `:sparkles: feat:` — Novo convite, funcionalidade interativa, novo recurso.
  - `:bug: fix:` — Correção de bugs, desalinhamentos visuais ou problemas de áudio.
  - `:recycle: refactor:` — Reconstrução de imagem em HTML/CSS puro, unificação de fontes.
  - `:art: style:` — Ajustes puramente estéticos, margens, cores e sombras.
  - `:wastebasket: chore:` ou `:fire: chore:` — Limpeza de arquivos obsoletos/lixo.
  - `:memo: docs:` — Atualizações de documentação, regras e README.
  - `:rocket: deploy:` — Ajustes específicos de build e deploy.

- **Checklist pré-commit**:
  1. `git status` para revisar tudo o que será versionado.
  2. Garantir que arquivos temporários e referências grandes foram limpos.
  3. `git add <arquivos>` e `git commit -m ":emoji: tipo: ..."`
  4. `git push origin main`

---

## 4. 🚀 Padrão para Atualizar a Vercel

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
