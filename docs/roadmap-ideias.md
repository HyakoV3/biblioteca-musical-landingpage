# Roadmap: ideias (I14–I18)

> **Ideia** = ainda **sem decisão** do dono. Quando for decidida e implementada, vai para [roadmap-implementadas.md](./roadmap-implementadas.md), mantendo o número; o que for prometido e não entregue vira pendência em [roadmap-pendencias.md](./roadmap-pendencias.md). Os números **I1 a I13** já foram usados: ideia nova começa em **I14**. Atualizado em 2026-12-02.

| # | Ideia | Por quê | Custo |
|---|---|---|---|
| **I14** | **Sitemap melhor**: `lastmod` real por página (hoje todas dizem `2026-12-01`, a data da política de privacidade) e `xhtml:link hreflang` declarando os três idiomas | O `lastmod` errado engana o Google; o `hreflang` no sitemap complementa o do HTML | Baixo (`gerar.py`) |
| **I15** | **`llms.txt` completo**: links das versões `/en/` e `/es/`, e citar o carrossel de capturas e o vídeo | Hoje só tem links em português | Baixo |
| **I16** | **Smart banner e deep links** | Adiado na revisão: o app não abre URLs, então não há para onde apontar | — (depende do app) |
| **I17** | **Conferir o aviso de idioma no Search Console** (Inspeção de URL): o robô do Google pode ser mandado para `/en/`? A revisão marcou como "não confirmei" | O Google desaconselha o redirecionamento automático; o aviso substituiu o redirecionamento, falta verificar o efeito | Baixo (manual) |
| **I18** | **Teste automatizado do carrossel e do vídeo no CI** (navegador sem cabeça): autoplay, volta ao início, troca de tema, `prefers-reduced-motion` | Hoje o CI só confere as páginas geradas, os links e o nginx; os bugs do carrossel foram achados à mão | Médio (dependência nova no CI) |

## Descartadas

- **YouTube com fachada (iframe)**: exige `frame-src` na CSP, texto novo na política e tem conformidade discutível; vídeo próprio + link simples resolve. Ver o resumo das decisões em [roadmap-implementadas.md](./roadmap-implementadas.md).
- **Carregar as mídias direto do GitHub em tempo real**: quebra "sem rastreadores" e a CSP.
