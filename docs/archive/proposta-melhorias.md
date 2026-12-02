# Proposta: melhorias da landing page (arquivada)

> **Arquivada em 2026-12-02: a proposta foi executada.** O que saiu está em [../roadmap-implementadas.md](../roadmap-implementadas.md), o que falta em [../roadmap-pendencias.md](../roadmap-pendencias.md) e o que ficou como ideia em [../roadmap-ideias.md](../roadmap-ideias.md). Este texto é histórico: **não reflete o estado atual** (por exemplo, a decisão "só tema escuro" foi revertida: o site mostra os dois temas, e a faixa estática virou carrossel).

Estado original: rascunho para decisão. Pesquisa feita em 2026-12-02.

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
- O `nginx` serve `Content-Security-Policy: default-src 'self'`. O vídeo **próprio** já é coberto (o `default-src` vale também para `media-src`); só um iframe externo exigiria afrouxar a CSP (`frame-src`).
- Já existem os **2 vídeos de demonstração** gravados para o Play (`~/Development/auxiliar/play-store/videos/`) e **15 capturas** 1080×1920 (claro e escuro), em português.

## Proposta

### 1. Capturas (alta prioridade, baixo risco)
- Uma faixa/carrossel logo abaixo do título com 4 a 6 telas: lista de hinos, letra com karaokê, partitura, afinador, metrônomo, gravador. Mostrar **claro e escuro** (o app suporta os dois).
- Imagens em WebP, com `width`/`height` e `alt` descritivo por idioma. **`loading="lazy"` só nas de baixo**: a captura do topo é candidata a LCP e não pode ser lazy (use `fetchpriority="high"`). Gerar `srcset` de 360 a 720 px, não 1080×1920.
- **Uma versão por idioma** (pt, en, es): o app troca de idioma por dentro, então dá para fotografar os três. Usar o pacote de exemplo (hinos de domínio público), como nas capturas do Play.

### 2. Vídeo (decisão: **hospedado no próprio site**, recomendado)
- **Opção A (recomendada):** `<video>` próprio, 15 a 25 s, **mudo, em loop**, sem áudio, com `poster`, `playsinline`, `preload="metadata"`. Duas fontes (WebM e MP4), alvo de ~1 a 2 MB. Mantém a promessa "sem rastreadores" e a CSP (só `media-src 'self'`). Respeitar `prefers-reduced-motion`: sem autoplay, só o `poster` com botão de tocar.
- **Opção B:** YouTube com fachada (imagem local, player só ao clicar, `youtube-nocookie.com`). **Cortada pela revisão** (ver abaixo): exige `frame-src`, texto novo na política e conformidade discutível, e o YouTube vai existir de qualquer jeito (o vídeo de prévia da Play só aceita URL do YouTube).
- **Link simples** para o canal/vídeo no YouTube (sem iframe) é compatível com a promessa e não custa nada.
- O vídeo não tem fala: incluir uma **descrição em texto** do que mostra (acessibilidade e SEO).

### 3. Botão de download
- Hoje o app está em **teste fechado**. Até publicar: botão principal "Participar do teste" (link de adesão do Play) ou o APK do GitHub, e o texto "Em breve na Google Play".
- Depois de publicado: **selo oficial** gerado em play.google.com/badges, do idioma da página, sem alterações, **no topo**, com o APK do GitHub como opção secundária ("baixar o APK").

### 4. Topo da página
- Uma frase de valor, **um** botão principal, uma captura ao lado (celular) ou abaixo.
- Provas que já existem e não precisam de avaliações: **código aberto (MIT)**, **sem anúncios, conta ou rastreadores**, **funciona sem internet** depois de baixar o conteúdo.

### 5. Descoberta (SEO) e compartilhamento
- JSON-LD `SoftwareApplication`/`MobileApplication` (nome, sistema Android, categoria, gratuito, idiomas). **Sem expectativa de rich result**: o Google exige `aggregateRating` ou `review`, e não vamos inventar avaliações. Fica por valor semântico, por último.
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

---

## Revisão independente (2026-12-02)

Revisão feita por um subagente (modelo Opus) que leu esta proposta, o site no ar e o código, e pesquisou fontes. **Legenda:** [Fato] = conferido em fonte ou no código pelo revisor; [Opinião] = recomendação dele; [Não confirmei] = não verificado. As fontes abaixo **não foram todas relidas por mim**; as datas da verificação de desenvolvedor, em especial, devem ser conferidas antes de decidir.

**Veredito:** para o visual (capturas, vídeo próprio, selo) a proposta serve; faltavam três coisas importantes e havia ajustes de detalhe.

### O que falta ou estava errado (por prioridade)

1. **O APK do GitHub e a versão da Play não se atualizam um pelo outro** [Fato no código; a assinatura pela Play é o padrão em apps novos]. O `release.yml` assina o APK com a chave de envio; a Play entrega o app com a chave dela. Quem instala por um lado precisa desinstalar para trocar, e **desinstalar apaga as gravações** (o `docs/apk-de-teste.md` do app já diz isso). A página precisa dizer "escolha uma fonte" e como guardar as gravações antes de trocar, nos 3 idiomas.
2. **Verificação de desenvolvedor do Android** [Fato segundo o revisor; **a confirmar**]: valendo no Brasil desde 30/09/2026 e global em 2027. Quem não for verificado só instala por um fluxo avançado ou pelo ADB. Pode ser preciso cadastrar a chave de envio no Play Console, e os passos de instalação da página ("permita apps desconhecidos") vão mudar. Fonte: <https://developer.android.com/developer-verification/guides>
3. **"Participar do teste" não serve para o público** [Fato]: o teste fechado só aceita listas de e-mail ou um Google Group, e o link de adesão só aparece com o app publicado. Para o botão servir, é preciso um **Google Group de entrada livre** e um texto em dois passos. Isso também ajuda nos 12 testadores por 14 dias. O selo oficial só entra quando o app estiver **publicado**. Fontes: <https://support.google.com/googleplay/android-developer/answer/9845334>, <https://support.google.com/googleplay/android-developer/answer/14151465>
4. **O redirecionamento automático de idioma (`js/lang.js`, já no ar) prejudica o SEO** [Fato]: o Google diz "Avoid automatically redirecting". O robô pode ser mandado para `/en/` [Não confirmei; testar na Inspeção de URL do Search Console]. **Correção:** trocar por um aviso que a pessoa escolhe aceitar (feita em PR separado). Fonte: <https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites>
5. **Vídeo em loop precisa de botão de pausa para todos** [Fato, WCAG 2.2.2]: conteúdo em movimento que começa sozinho e passa de 5 s. `prefers-reduced-motion` ajuda, mas não substitui o botão. Como o vídeo não tem som, a descrição em texto atende o 1.2.1; legendas não são exigidas. Fontes: <https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html>, <https://www.w3.org/WAI/WCAG22/Understanding/audio-only-and-video-only-prerecorded.html>
6. **Lazy e desempenho** [Fato]: a captura do topo não pode ser lazy (<https://web.dev/articles/lcp-lazy-loading>). Com `autoplay`, o `preload="metadata"` é ignorado e o download começa na hora: iniciar o vídeo só quando entrar na tela (IntersectionObserver).
7. **nginx** [Fato]: `mp4`, `webm` e `avif` não estão no `location` de cache, então o vídeo sai sem `Cache-Control`. A faixa de bytes já funciona. Com cache longo e nomes fixos, uma captura trocada fica velha no navegador: pôr um **hash no nome** pelo `gerar.py` [Opinião]. **O site no ar não manda HSTS**, embora o comentário do `seguranca.conf` dissesse que o proxy cuida disso (corrigido em PR separado).
8. **Privacidade do site, não só do app** [Opinião, com base na decisão Breyer sobre IP]: a política diz "Vale para o app", mas o site guarda IPs nos logs do nginx e do proxy. Falta uma seção curta **"Este site"** (logs, prazo de guarda, `localStorage` só para tema e idioma) e o `--anonymize-ip` do GoAccess. **Depende de decisão do responsável** (prazo de guarda dos logs); não foi feita.
9. **Medição** [Opinião]: clique em link externo não aparece no log do nginx. Para contar, usar redirecionamentos locais (`location = /baixar/apk { return 302 ...; }`) e o `download_count` da API de releases do GitHub.
10. **Confiança e risco de nome** [Opinião]: "não oficial, sem vínculo com nenhuma igreja ou instituição"; publicar o SHA-256 do certificado e o `SHA256SUMS` do APK. **Confirmar que as 15 capturas e os 2 vídeos não mostram hino real** [Não confirmei; foram feitos só com o pacote de exemplo]. Atribuição da marca: "Android is a trademark of Google LLC." Fonte: <https://developer.android.com/distribute/marketing-tools/brand-guidelines>
11. **Selo da Play:** acrescentar o tamanho mínimo (28 px de altura no digital); o gerador antigo `play.google.com/badges` redireciona para o Partner Marketing Hub: <https://partnermarketinghub.withgoogle.com/brands/google-play/google-play/lockups-icons-badges/#badges>

### Cortar ou adiar [Opinião do revisor, aceita nesta proposta]

- **Opção B (iframe do YouTube): cortada.** Vídeo próprio no site + link simples para o YouTube.
- **Capturas em claro e escuro nos 3 idiomas (~36 imagens): só o tema escuro** (o padrão do site; o tema é por classe, então `<picture media>` não acompanha o botão de tema).
- **Carrossel:** trocar por faixa estática com rolagem horizontal (`scroll-snap`), sem rotação automática.
- **Smart banner e deep links:** adiar (o app não abre URLs).
- **JSON-LD:** opcional, por último.

### Ordem revisada

1. **PR pequeno (feito, ver PR 2):** aviso de idioma no lugar do redirecionamento e HSTS no nginx. Fica para depois a seção "Este site" (depende do prazo de guarda dos logs).
2. Decidir a assinatura e a verificação de desenvolvedor, e escrever o aviso **GitHub × Play** nos 3 idiomas.
3. Capturas: só tema escuro, `srcset`, a do topo sem lazy, nomes com hash, faixa estática.
4. Vídeo próprio: botão de pausa, `prefers-reduced-motion`, IntersectionObserver, cache de mp4/webm, descrição em texto, link para o YouTube.
5. Google Group aberto e botão de teste em dois passos; o selo só com o app publicado.
6. Redirecionamentos `/baixar/*` para medir, `og:image` nova (com `og:image:alt`) e JSON-LD por último.
