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
   - Todo novo convite **deve obrigatoriamente** incluir no `<head>` do seu `index.html` o script de resolução dinâmica de base:
     ```html
     <!-- Resolução dinâmica universal para file://, servidores locais e Vercel (cleanUrls sem barra final) -->
     <script>
       (function () {
         if (window.location.protocol !== 'file:') {
           const path = window.location.pathname;
           if (
             path.endsWith('/slug-do-cliente') ||
             path.endsWith('/slug-do-cliente/') ||
             path.endsWith('/slug-do-cliente/index.html')
           ) {
             const base = document.createElement('base');
             base.href = '/slug-do-cliente/';
             document.head.prepend(base);
           }
         }
       })();
     </script>
     ```
     *Sem essa tag, URLs limpas na Vercel (ex: `/slug-do-cliente`) tentarão carregar assets relativos (`./convite/...`, `./som-de-fundo.mp3`) na raiz do domínio, quebrando imagens e áudio.*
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
   - Apenas os arquivos da pasta do cliente (`slug-do-cliente/*`).
   - Exemplo: `:sparkles: feat(dr-rodrigo-almeida): implementa convite interativo com abertura 3D e seções completas`
2. **Commit da Central de Convites**:
   - Apenas as alterações no `index.html` raiz (Galeria, Carrossel e Lista).
   - Exemplo: `:sparkles: feat(central): integra Dr. Rodrigo Almeida na galeria, carrossel e lista`
3. **Commit de Limpeza (quando aplicável)**:
   - Apenas a remoção de arquivos obsoletos/lixo.
   - Exemplo: `:fire: chore(dr-rodrigo-almeida): remove arquivos temporários de rascunho e referências pdf`
4. **Commit de Correção (quando aplicável)**:
   - Apenas o fix pontual.
   - Exemplo: `:bug: fix(dr-rodrigo-almeida): corrige resolução de assets relativos e áudio na Vercel`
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
