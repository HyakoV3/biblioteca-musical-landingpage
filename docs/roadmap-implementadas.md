# Roadmap: implementadas (I1–I13, I19–I25)

> **Implementada** = saiu do papel, está na `main` e foi testada. Este arquivo é o **sumário do histórico**: o que sobrou de pendência de cada item está em [roadmap-pendencias.md](./roadmap-pendencias.md), e o que ainda é ideia sem decisão em [roadmap-ideias.md](./roadmap-ideias.md). A proposta que originou tudo, já arquivada, está em [archive/proposta-melhorias.md](./archive/proposta-melhorias.md).
>
> O número é a identidade do item, não a ordem: nada é renumerado ao mudar de arquivo. Uma ideia nova entra como **I26 ou mais** em `roadmap-ideias.md` (I14 a I18 já estão lá).
>
> ⚠️ **Estar aqui não quer dizer "está no ar".** O deploy é automático (webhook do Dokploy a cada push na `main`), mas confira sempre o site depois do merge.

Feito em 2026-12-02, em treze PRs (#1 a #13) mais uma configuração fora do código (I12); I20 a I24 em 2026-12-08 (PRs #22 a #27 e configurações fora do código).

| # | O que foi | PR | Estado | O que sobrou |
|---|---|---|---|---|
| **I1** | Aviso de idioma no lugar do redirecionamento automático (o Google desaconselha o redirecionamento) e HSTS no nginx. A pessoa aceita ou fecha o aviso; a escolha fica em `bm:lang` | #2 | ✅ no ar | Testar na Inspeção de URL do Search Console → **I17** |
| **I2** | Capturas reais (6 telas × 3 idiomas, WebP 360/540/720 com `srcset`), hoje em **carrossel** no padrão do PrimeVue v4: setas, indicadores, circular, autoplay de 4 s, pausa por mouse/foco/aba oculta, botão de pausa e `prefers-reduced-motion` | #5, #6, #9 | ✅ no ar, nos dois temas e nos 3 idiomas | — |
| **I3** | Vídeo de demonstração próprio (mudo, ~20 s, WebM + MP4 + poster, ~200 KB cada), só começa ao entrar na tela, botão de pausa (WCAG 2.2.2), descrição em texto | #5, #6 | ✅ no ar (escuro e claro, nos 3 idiomas) | — |
| **I4** | `preparar_midia.py`: converte as mídias com hash do conteúdo **e dos parâmetros** no nome, gera numa pasta temporária (falha não deixa nada pela metade) e mostra os erros reais. nginx com cache de 1 ano `immutable` só para arquivos com hash | #3, #5 | ✅ no ar | — |
| **I5** | Medir downloads sem rastreadores: o botão passa por `/baixar/github` (302 para os releases), que entra no log do nginx; `Disallow: /baixar/` no `robots.txt`; o CI testa o 302 | #3, #4, #5 | ✅ no ar | Contar no GoAccess e o viés dos bots → **P9** |
| **I6** | Provas no topo (código aberto MIT, sem anúncios/conta/rastreadores, funciona sem internet), aviso "escolha uma fonte" (APK do GitHub × Play: chaves diferentes, desinstalar apaga as gravações) e nota de marca ("sem vínculo com nenhuma igreja ou instituição", "Android é uma marca da Google LLC") | #4 | ✅ no ar | Confirmar o texto da nota → **P7** |
| **I7** | JSON-LD `MobileApplication` na página inicial, **sem** `aggregateRating`/`review` (não há avaliações e não vamos inventar) | #4 | ✅ no ar | Sem expectativa de rich result |
| **I8** | `og:image` por idioma (1200×630, com as 3 primeiras capturas), com `og:image:width/height`, `og:image:alt` e `twitter:image:alt` | #7 | ✅ no ar | — |
| **I9** | `charset utf-8` no nginx (o `llms.txt` aparecia com "karaokÃª"), também para CSS, JSON e SVG | #8 | ✅ no ar | — |
| **I10** | Rodapé em duas linhas: aviso em cima, links (Privacidade, GitHub, Contato) embaixo | #11 | ✅ no ar | — |
| **I11** | Seção "Partituras nos tons dos instrumentos" removida (informação demais); o cartão "Partitura por instrumento" continua citando os tons | #10 | ✅ no ar | — |
| **I12** | Deploy automático: webhook do GitHub (evento `push`) para o Dokploy. O endereço tem um token e fica **só** na configuração do webhook, nunca em arquivo do repositório (público) | fora do código | ✅ ping 200 | — |
| **I13** | Código do **tema claro** nas capturas e no vídeo: o CSS mostra a versão do tema atual (`html.dark-mode`); o vídeo troca no mesmo ponto; a versão clara só vale se vier do mesmo idioma da escura; sem os arquivos claros mostra as escuras | #9 | ✅ no ar: capturas e vídeos claros nos 3 idiomas | — |
| **I19** | Ícones do Iconify **sem CDN**: `icones/subset.json` local (7 ícones: Lucide para os seis cartões de recurso e o logo do GitHub do Simple Icons), embutidos como SVG inline pelo `gerar.py`; `icones/atualizar_subset.py` atualiza o subset à mão. Nenhuma requisição externa | #13 | ✅ no ar | Selo oficial da Play → **P2** |
| **I20** | Política e recursos acompanhando o app na `v0.3.42-rc42`: permissões `FOREGROUND_SERVICE_MEDIA_PLAYBACK` e `FOREGROUND_SERVICE_MICROPHONE` com o motivo, diagnóstico de som listando saída de áudio e memória, filtro de ruído do gravador processado no aparelho, escolhas por hino; cartões de karaokê e gravador citam pulo de parte, laço de trecho e filtro de ruído; data da política em 8 de dezembro de 2026. Conferido contra o `AndroidManifest.xml` e o `docs/funcionalidades.md` do app | #22 | ✅ no ar | "Só a minha voz", capturas e vídeo novos (esperam a rc43), cartões de recursos novos e estado da Play → [roadmap-ideas.md](./roadmap-ideas.md) |
| **I21** | Rodapé em duas linhas também antes da frase da marca: "…ou instituição." e, abaixo, "Android é uma marca da Google LLC." (chave `site.rodape_marca`, nos 3 idiomas) | #24 | ✅ no ar | — |
| **I22** | **vandame-bot** revisando as PRs (`claude-code-review.yml`, token enterprise com fallback para o pessoal, prompt adaptado a um site estático) e workflow manual `Vandame manual` (`diagnostico` dos tokens e `projeto-inteiro`, que abre uma issue). Os 4 secrets estão no repositório; os tokens do Claude falhavam por lixo de colagem (`0~` na frente), regravados e conferidos | #23, #25 | ✅ no ar | Revisão não roda em `synchronize` (só `opened`, `ready_for_review`, `reopened`) → **P10** |
| **I23** | **Proteção da `main`**: só por PR, check obrigatório `Site (páginas geradas e imagem)`, conversas resolvidas, sem force push nem exclusão, vale também para administradores (mesmas regras do app) | fora do código | ✅ ativa | — |
| **I24** | Correções da revisão do projeto inteiro (issue #26): alvos de toque de 44 px, indicadores do carrossel com contraste e área de 44 px, aviso de idioma sem sobreposição, `absolute_redirect off`, `server_tokens off`, `gzip_vary`, CSP sem `data:` e com `object-src 'none'`, `aria-pressed` no tema, erro de `<source>` do vídeo, CI com `git add -N`, README | #27 | ✅ no ar | Itens não aplicados e o motivo estão na issue #26 → **P10** |
| **I25** | Refatoração guiada pelo Tezcat (perfil `standard`): `gerar.py` dividido em 8 módulos (`config`, `textos`, `svgs`, `midia`, `layout`, `secoes`, `paginas`, `saidas`), `preparar_midia.py` com `midia_conversao.py`, e `main` do `verificar_traducoes.py`, `atualizar_subset.py` e `mostrarAviso` do `lang.js` em funções pequenas. Páginas geradas idênticas byte a byte; de 28 violações (12 FAIL) para 5 (0 FAIL), nota média 90,0 → 99,9 | #30 | ✅ no ar | 5 avisos leves restantes (parâmetros em `preparar_midia.py`) |

## Como foi decidido (resumo das escolhas que não estão óbvias no código)

- **Vídeo próprio, não YouTube.** Um iframe do YouTube carrega recursos do Google na página e contraria "sem rastreadores" e a CSP `default-src 'self'`. O YouTube vai existir de qualquer jeito (o vídeo de prévia da Play só aceita URL do YouTube), e o site só ganha um **link simples** → **P4**.
- **Os dois temas (revertendo a recomendação inicial de só escuro).** O dono pediu que as capturas e o vídeo acompanhem o botão de tema.
- **Carrossel com autoplay (revertendo "faixa estática, sem rotação").** Pedido do dono; o custo de acessibilidade é pago com a pausa por mouse/foco, o botão de pausa e `prefers-reduced-motion`.
- **Ícones: sem logo da Play nem da App Store.** O logo da Play só entra como o selo oficial, quando o app for publicado (P2); não há app para iOS, então um ícone da App Store prometeria o que não existe.
- **Mídia no repositório, não no GitHub em tempo real.** A página promete "sem rastreadores" e tem CSP restrita; carregar de `raw.githubusercontent.com` faria o navegador de cada visitante falar com o GitHub.
- **A Play re-assina o app** (App Signing), então o APK do GitHub e a versão da Play não se atualizam um pelo outro. O texto do aviso vem do `release.yml` e do `apk-de-teste.md` do app.
