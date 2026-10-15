# ✉️ Central de Convites Interativos de Alto Padrão

Plataforma de apresentação, homologação e experiência imersiva de convites virtuais de luxo para formaturas e eventos sociais exclusivos.

---

## 🏛️ Projetos Disponíveis

### 1. Dra. Mylena Gomes — Odontologia
- **Rota**: [`/dra-mylena-gomes`](https://denyse-convites.vercel.app/dra-mylena-gomes)
- **Favicon Oficial**: Selo de cera dourado personalizado da Dra. Mylena (`/dra-mylena-gomes/assets/selo.png`).
- **Experiência Interativa**:
  - **Envelope Digital com Lacre de Cera**: Animação de rompimento do lacre com abertura realista e transição fluida para o convite completo.
  - **Trilha Sonora Integrada**: *A Sky Full of Stars — Coldplay* executada automaticamente ao abrir o envelope, com streaming sob demanda e botão flutuante com indicador de ondas douradas.
  - **Globo de Festa Interativo**: Desce suavemente ao rolar até a seção de Open Bar / Comemoração, balançando de forma pendular realista e projetando feixes de luz volumétricos dourados (versão original com gradiente cônico rotativo duplo).
  - **Dra. Mylena Dançando na Pista**: Animação rítmica fluida simulando GIF a partir de 4 poses sequenciais da anfitriã, sincronizada ao beat da música (125 BPM) com quique elástico e sombra dinâmica.
  - **Alimentos e Bebidas Animados**: 7 itens flutuantes exclusivos (4 de Open Food e 3 de Open Bar) com movimentos rápidos de rotação alternada e elevação vertical orgânica.
  - **Contador Regressivo Dinâmico**: Contagem regressiva em tempo real para 22/01/2027 às 20h com degradê vertical (#7e0000 – #bd0e0e – #7e0000) e tipografia oficial *Cloud Soft*.
  - **Ações Diretas**: Confirmação via WhatsApp ((98) 98888-9333), Localização no Google Maps (New Palace Eventos), Adicionar à Agenda e Manual do Convidado.

### 2. Dra. Emilly Victoria — Medicina
- **Rota**: [`/dra-emilly-victoria`](https://denyse-convites.vercel.app/dra-emilly-victoria)
- **Favicon Oficial**: Brasão EV em selo de cera oficial (`/dra-emilly-victoria/favicon.png`).
- **Experiência Interativa**:
  - **Envelope com Faixa Transversal de Cetim**: Animação coordenada que rompe simultaneamente o lacre de cera e desfaz a faixa de cetim em duas metades.
  - **Trilha Sonora Imersiva**: *Terra Prometida — João Gomes* com início ao abrir o envelope e controles flutuantes responsivos.
  - **Contador Regressivo**: Contagem regressiva em tempo real para 10/02/2027.
  - **Ações Rápidas**: Confirmação via WhatsApp (+55 98 8561-5421) e Localização no Google Maps.
  - **Fidelidade Visual 100%**: Exibição nítida dos assets originais em alta resolução.

---

## 🛡️ Segurança e Acesso ao Portal

A página inicial (`/`) conta com uma camada de proteção por PIN numérico de 6 dígitos:
- **PIN Oficial de Acesso**: `926535` (configurado na variável de ambiente `PORTAL_PASSWORD`).
- **Teclado Virtual Moderno & Inputs Focados**: Digitação sequencial automática com feedback visual tátil, animação de shake em caso de erro e suporte a teclado físico.
- **Validação Serverless**: Endpoint `/api/verify` com verificação de credenciais em edge.
- **Persistência de Sessão**: Autorização salva em `sessionStorage` para navegação fluida entre abas.

---

## 🎠 Visual da Central de Convites

- **Rolling Gallery 3D Cilíndrico/Esférico (Estilo ReactBits)**: Apresentação panorâmica contínua com múltiplos cards visíveis simultaneamente dispostos em um anel tridimensional.
- **Cards Compactos & Proporções Sofisticadas**: Dimensões reduzidas e balanceadas para evitar sobreposição de elementos do cabeçalho ou rodapé.
- **Física & Interatividade Fluida**:
  - Rotação contínua com arrasto (mouse e touch), inércia com momentum e atrito suave.
  - *Spring snapping* magnético automático para centralizar o card mais próximo ao soltar.
  - *Tilt 3D reativo*: inclinação e rotação orgânica da galeria acompanhando o cursor do usuário.
  - *Reflexo especular dinâmico*: ponto de luz suave que percorre o vidro fosco dos cards conforme o ponteiro se move.
  - Navegação por setas, botões de projeto, atalhos de teclado (`←` e `→`) e clique direto para focar qualquer card lateral.
- **Design de Alta Elevação**: Paleta com dourados metálicos, *glassmorphism*, sombras cinematográficas e tipografia premium.

---

## ⚡ Estratégias de Otimização e Performance de Carregamento

Para garantir abertura ultra-rápida mesmo em conexões móveis sem degradar a qualidade das imagens (mantendo 100% da fidelidade PNG sem conversão destrutiva):

1. **Streaming de Áudio sob Demanda (`preload="none"`)**:
   - O arquivo de música de fundo (~5.8 MB) não é mais pré-carregado no carregamento da página. Ele só inicia o download via streaming de chunks (HTTP range requests 206) quando o usuário toca no selo para abrir o envelope, liberando mais de 5 MB de banda no primeiro segundo.
2. **Preloading Prioritário Above-the-Fold**:
   - As tags `<link rel="preload">` no cabeçalho focam exclusivamente nos assets visíveis na primeira tela: o envelope fechado e o selo de cera.
   - Os quadros de animação da pista (Dra. Mylena dançando) e comidas/bebidas são baixados em segundo plano após o evento `load` da página de forma assíncrona.
3. **Compressão PNG 100% Lossless**:
   - Os arquivos PNG contínuos e elementos flutuantes passaram por recompressão com otimização de filtros scanline e nível 9 de compressão DEFLATE (ex.: `convite.png` reduzido de 4.7 MB para 3.6 MB), economizando mais de 1.1 MB sem alteração de um único pixel de resolução.
4. **Cache Imutável em Edge CDN (`vercel.json`)**:
   - Configuração de cabeçalhos HTTP `Cache-Control: public, max-age=31536000, immutable` para todas as imagens, arquivos de áudio, fontes e ícones. Em visitas recorrentes ou transições de tela, o carregamento do cache local ocorre em 0 ms.
5. **Prevenção Rigorosa de Rolagem Horizontal**:
   - Travamento com `overflow-x: hidden` e `width: 100%` em `html`, `body`, `.site-container` e `.convite-wrapper`, impedindo qualquer barra de scroll lateral durante animações de rotação e oscilação de elementos.

---

## 📱 Otimização para Meta & WhatsApp (Open Graph)

- Banners dedicados de 1200x630 (`og-image.jpg`) gerados e otimizados (< 110 KB) para cada convite e para o portal raiz.
- Metadados completos com URLs absolutas HTTPS (`https://denyse-convites.vercel.app/...`), `og:image:secure_url`, dimensões explícitas e MIME types em conformidade com as diretrizes do scraper `facebookexternalhit/1.1`.

---

## 💻 Execução e Testes Locais

Você pode rodar e testar a Central e os convites em sua máquina localmente de 3 maneiras práticas:

1. **Servidor Node.js Nativo com Zero Dependências (Recomendado)**:
   ```bash
   npm start
   # ou
   node server.js
   ```
   Inicia instantaneamente o servidor de alta performance:
   - Central de Convites: [http://localhost:3000/](http://localhost:3000/)
   - Dra. Mylena Gomes: [http://localhost:3000/dra-mylena-gomes](http://localhost:3000/dra-mylena-gomes)
   - Dra. Emilly Victoria: [http://localhost:3000/dra-emilly-victoria](http://localhost:3000/dra-emilly-victoria)
   - Código PIN: `926535` (validação local com endpoint `/api/verify` integrado).

2. **Abertura Direta no Navegador (`file://`)**:
   - Dê um duplo clique no arquivo `index.html` da raiz ou abra qualquer convite diretamente no navegador.
   - O portal detecta o ambiente offline e desbloqueia instantaneamente com o PIN `926535`.
   - Todos os assets (imagens PNG, áudios MP3 e fontes) contam com resolução relativa e fallbacks imediatos para nunca apresentar erro de arquivo não encontrado (`ERR_FILE_NOT_FOUND`).

3. **Outros Servidores Estáticos (`npx serve`, `python3 -m http.server`)**:
   - Totalmente compatível graças à injeção dinâmica de `<base>` e tratamento inteligente de rotas.

---

## 🚀 Deploy e Infraestrutura

- **Hospedagem**: [Vercel](https://vercel.com)
- **Domínio de Produção**: `https://denyse-convites.vercel.app`
- **Configuração de rotas limpas**: Gerenciamento de rotas e segurança via `vercel.json`.

