# ✉️ Central de Convites Interativos de Alto Padrão

Plataforma de apresentação, homologação e experiência imersiva de convites virtuais de luxo para formaturas e eventos sociais exclusivos.

---

## 🏛️ Projetos Disponíveis

### 1. Dra. Mylena Gomes — Odontologia
- **Rota**: [`/dra-mylena-gomes`](https://denyse-convites.vercel.app/dra-mylena-gomes)
- **Experiência Interativa**:
  - Envelope digital com lacre de cera personalizado.
  - Animação de quebra de lacre com abertura realista e transição fluida para o convite completo.
  - Trilha sonora integrada (*A Sky Full of Stars — Coldplay*) com reprodução automática ao abrir e controles de áudio (botão flutuante com ondas sonoras douradas).
  - Contador regressivo dinâmico para a data do evento (22/01/2027 às 20h) com degradê vertical (#7e0000 – #bd0e0e – #7e0000) e tipografia Cloud Soft sobre base de proteção visual.
  - Botões de ação direta: Confirmação de Presença via WhatsApp ((98) 98888-9333), Localização via Google Maps, Adicionar ao Calendário e Manual do Convidado.

### 2. Dra. Emilly Victoria — Medicina
- **Rota**: [`/dra-emilly-victoria`](https://denyse-convites.vercel.app/dra-emilly-victoria)
- **Experiência Interativa**:
  - Envelope com faixa transversal de cetim e lacre de cera sobreposto.
  - Animação sincronizada de abertura desfazendo a faixa e o lacre simultaneamente.
  - Trilha sonora imersiva (*Terra Prometida — João Gomes*) com início na abertura e controles de áudio interativos.
  - Contador regressivo para o grande dia (10/02/2027).
  - Ações diretas: Confirmação via WhatsApp (+55 98 8561-5421) e Localização no Google Maps.
  - Renderização com fidelidade fidedigna 100% dos assets originais em alta definição.

---

## 🛡️ Segurança e Acesso ao Portal

A página inicial (`/`) conta com uma camada de proteção por PIN numérico de 6 dígitos:
- **Teclado Virtual Moderno & Input Focado**: Interface tátil de alta fidelidade visual.
- **Validação Serverless**: Endpoint `/api/verify` validando com a variável de ambiente `PORTAL_PASSWORD` (`926535`).
- **Persistência de Sessão**: Armazenamento seguro de autorização na sessão do navegador.

---

## 🎠 Visual da Central de Convites

- **Carrossel 3D Espiral Orbital**: Apresentação tridimensional dos convites com profundidade (`perspective: 1200px`), rotação orbital e elevação gradual.
- **Interatividade Completa**: Navegação por setas, indicadores de paginação, toque/swipe em dispositivos móveis, teclas de seta do teclado e clique direto nos cards.
- **Estética Ultra-Elevada**: Paleta com dourados metálicos, vidro fosco (*glassmorphism*), sombras cinematográficas e tipografia clássica (Cinzel & Montserrat).

---

## 📱 Otimização para Meta & WhatsApp (Open Graph)

- Banners dedicados de 1200x630 (`og-image.jpg`) gerados e otimizados (< 110 KB) para cada convite e para o portal raiz.
- Metadados completos com URLs absolutas HTTPS (`https://denyse-convites.vercel.app/...`), `og:image:secure_url`, dimensões explícitas e MIME types em conformidade com as diretrizes do scraper `facebookexternalhit/1.1`.

---

## 🚀 Deploy e Infraestrutura

- Hospedagem: [Vercel](https://vercel.com)
- Domínio de Produção: `https://denyse-convites.vercel.app`
- Configuração de rotas limpas via `vercel.json`.
