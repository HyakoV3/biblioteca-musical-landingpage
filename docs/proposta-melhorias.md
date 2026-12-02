# Proposta: melhorias da landing page (rascunho)

Estado: **rascunho para decisão**. Nada disto está implementado. Pesquisa feita em 2026-12-02.

## Resumo

Hoje a página tem texto, ícone e links. Falta **mostrar o app**. A proposta é: capturas reais de tela no topo, um vídeo curto de demonstração e o botão da Google Play assim que o app estiver publicado, **sem abrir mão do que a página promete** (sem rastreadores, CSP restrita).

A decisão mais importante é **como colocar o vídeo**, porque um iframe do YouTube entra em conflito com a promessa de privacidade (ver "Vídeo").

## O que a pesquisa diz (e o que não diz)

- **Acima da dobra:** uma frase de valor curta e **um** botão principal; texto longo afasta. Capturas reais do produto perto do topo são o padrão. Fontes: [Unbounce](https://unbounce.com/landing-pages/10-ways-to-increase-conversions-on-mobile-app-landing-pages/), [Bitly](https://bitly.com/blog/app-landing-page/), [CleverTap](https://clevertap.com/blog/mobile-app-landing-page/).
- **Vídeo:** as fontes favorecem, e dizem para focar no **benefício** (estudar a sua voz com letra e partitura), não numa lista de funções. A cifra citada ("até 80% mais conversões") é de um fornecedor e **não foi verificada**; não há estudo controlado comparando layouts.
- **Selo da Google Play:** usar o gerador oficial, **sem alterar cor nem layout**, com a versão do idioma da página e espaço livre de 1/4 da altura. Fonte: [badges (developer.android.com)](https://developer.android.com/distribute/tools/promote/badges). Várias cópias antigas na web citam regras superadas; valem as páginas do developer.android.com.
- **Dados estruturados:** o Google oferece rich results para apps (`SoftwareApplication`, com `MobileApplication`). Sem garantia de aparecer. Fonte: [Google Search Central](https://developers.google.com/search/docs/appearance/structured-data/software-app). A documentação que achei mostra `MobileApplication` junto de `VideoGame`; **falta confirmar** se vale sozinho e quais propriedades são obrigatórias, no teste de rich results.
- **Vídeo e desempenho:** para uma demonstração curta, o padrão recomendado pela web.dev é `<video autoplay muted loop playsinline>` com WebM e MP4, `poster` e carregamento sob demanda. Fonte: [web.dev, video performance](https://web.dev/learn/performance/video-performance). Não achei comparação medida entre isso e um iframe do YouTube; o iframe puxa JavaScript de terceiros.
- **YouTube e privacidade:** `youtube-nocookie.com` **sozinho não resolve**; as fontes divergem sobre a conformidade com a GDPR (Swarmify, o módulo `youtube_cookies` do Drupal e outros dizem que não basta; a documentação de uma biblioteca diz que o clique vale como consentimento). Uma "fachada" (imagem local que só carrega o player ao clicar) é boa para desempenho e reduz o que carrega antes do consentimento, mas **não é parecer jurídico**. Fontes: [Swarmify](https://swarmify.com/blog/what-is-youtube-nocookie/), [react-lite-youtube-embed](https://ibrahimcesar.github.io/react-lite-youtube-embed/docs/privacy).

## Restrições do projeto que pesam na decisão

- A página afirma **"sem rastreadores"** e a política de privacidade diz que o app não envia dados. Um iframe do YouTube carrega recursos do Google na página.
- O `nginx` serve `Content-Security-Policy: default-src 'self'`. Qualquer vídeo ou iframe externo exige afrouxar a CSP (`frame-src`).
- Já existem os **2 vídeos de demonstração** gravados para o Play (`~/Development/auxiliar/play-store/videos/`) e **15 capturas** 1080×1920 (claro e escuro), em português.

## Proposta

### 1. Capturas (alta prioridade, baixo risco)
- Uma faixa/carrossel logo abaixo do título com 4 a 6 telas: lista de hinos, letra com karaokê, partitura, afinador, metrônomo, gravador. Mostrar **claro e escuro** (o app suporta os dois).
- Imagens em WebP, com `width`/`height` e `loading="lazy"` (evita salto de layout), `alt` descritivo por idioma.
- **Uma versão por idioma** (pt, en, es): o app troca de idioma por dentro, então dá para fotografar os três. Usar o pacote de exemplo (hinos de domínio público), como nas capturas do Play.

### 2. Vídeo (decisão: **hospedado no próprio site**, recomendado)
- **Opção A (recomendada):** `<video>` próprio, 15 a 25 s, **mudo, em loop**, sem áudio, com `poster`, `playsinline`, `preload="metadata"`. Duas fontes (WebM e MP4), alvo de ~1 a 2 MB. Mantém a promessa "sem rastreadores" e a CSP (só `media-src 'self'`). Respeitar `prefers-reduced-motion`: sem autoplay, só o `poster` com botão de tocar.
- **Opção B:** YouTube com fachada (imagem local, player só ao clicar, `youtube-nocookie.com`). Exige `frame-src` na CSP, uma frase nova na política de privacidade nos 3 idiomas e aceitar que a conformidade é discutível (ver acima). Só vale se o objetivo for a descoberta pelo próprio YouTube.
- **Link simples** para o canal/vídeo no YouTube (sem iframe) é compatível com a promessa e não custa nada.
- O vídeo não tem fala: incluir uma **descrição em texto** do que mostra (acessibilidade e SEO).

### 3. Botão de download
- Hoje o app está em **teste fechado**. Até publicar: botão principal "Participar do teste" (link de adesão do Play) ou o APK do GitHub, e o texto "Em breve na Google Play".
- Depois de publicado: **selo oficial** gerado em play.google.com/badges, do idioma da página, sem alterações, **no topo**, com o APK do GitHub como opção secundária ("baixar o APK").

### 4. Topo da página
- Uma frase de valor, **um** botão principal, uma captura ao lado (celular) ou abaixo.
- Provas que já existem e não precisam de avaliações: **código aberto (MIT)**, **sem anúncios, conta ou rastreadores**, **funciona sem internet** depois de baixar o conteúdo.

### 5. Descoberta (SEO) e compartilhamento
- JSON-LD `SoftwareApplication`/`MobileApplication` (nome, sistema Android, categoria, gratuito, idiomas), validado no teste de rich results.
- `og:image` já existe; trocar por uma imagem com captura de tela real quando houver.
- Medir sem rastreadores: o servidor já tem GoAccess lendo os logs do nginx; dá para contar visitas e cliques de download **sem JavaScript de análise**.

## Ordem sugerida
1. Capturas nos 3 idiomas + faixa/carrossel (1 PR).
2. Vídeo próprio com `poster` e `prefers-reduced-motion` (1 PR).
3. Selo da Play e link de adesão, quando o app for publicado ou o link de teste existir.
4. JSON-LD e `og:image` novo.

## Pontos em aberto (decisão do responsável)
- Vídeo próprio (A) ou YouTube com fachada (B)?
- Mostrar as capturas só no tema escuro (a página é escura por padrão) ou os dois?
- Texto do botão enquanto o app está em teste fechado.
- Quer um canal do YouTube só como link, para quem prefere assistir lá?
