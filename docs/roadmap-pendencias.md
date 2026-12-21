# Roadmap: pendências (P3–P10)

> **Pendência** = coisa já decidida, ou já prometida, que não foi entregue. Ideia sem decisão do dono está em [roadmap-ideias.md](./roadmap-ideias.md); o que já virou código, em [roadmap-implementadas.md](./roadmap-implementadas.md). Atualizado em 2026-12-21. (P2, Google Play e selo oficial, foi entregue: link e botão na PR #38, selo oficial por idioma na PR #40; ver I26.) (Mídia de 2026-12-21, entregue: capturas e vídeos de ~59 s da 1.3.0 (PR #47, I27) e carrossel de 21 telas com o vídeo completo na home (PR #48, I28); P4 segue aberto até o dono mandar as URLs do YouTube.) (P1, vídeos no tema claro, foi entregue: ver I3 e I13.) (A barra de status estilo iOS nas capturas, antes em P10, foi resolvida em 2026-12-21 com o "9:41" do modo demonstração do Android: ver I27.)

| # | Pendência | Veio de | Depende de | Urgência |
|---|---|---|---|---|
| **P3** | **Botão do teste fechado** em dois passos ("entre no grupo" e "baixe pelo link do teste"). O teste fechado só aceita lista de e-mails ou Google Group; precisa de um **Google Group de entrada livre**. Ajuda também nos 12 testadores por 14 dias | proposta | dono criar o grupo | 💤 |
| **P4** | **Link do YouTube** em cada idioma (link simples, sem iframe). Os títulos e as descrições já foram escritos (pt, en, es); os vídeos de ~59 s já estão no site (PR #47 e #48); falta o dono publicar o vídeo de divulgação em 3 idiomas (não listado, para a ficha da Play e o canal) e mandar as URLs do YouTube | proposta | dono | 💤 |
| **P5** | **Verificação de desenvolvedor do Android** (a revisão cita vigência no Brasil desde 30/09/2026 e global em 2027, **a confirmar**) e o que isso muda nos passos de instalação da página ("permita apps desconhecidos"). Pode exigir cadastrar a chave de envio no Play Console. Fonte: <https://developer.android.com/developer-verification/guides> | revisão | conferir as datas | ⚠️ Os passos de instalação podem ficar desatualizados |
| **P6** | **Seção "Este site" na política de privacidade**: a política diz "Vale para o app", mas o site guarda IPs nos logs do nginx e do proxy. Falta dizer o que (logs, prazo de guarda, `localStorage` só para tema e idioma) e usar `--anonymize-ip` no GoAccess | revisão | **dono decidir o prazo de guarda dos logs** | ⚠️ A promessa de privacidade do site precisa ser verdadeira também para o site |
| **P7** | **Confirmar o texto "sem vínculo com nenhuma igreja ou instituição"** (está em todas as páginas; o projeto se chamava BibliotecaMusical-CCB) | I6 | dono | 💤 |
| **P8** | **Publicar o SHA-256 do certificado** e o `SHA256SUMS` do APK na página. (O vídeo sem "Carregando a partitura…" e a descrição em texto citando contagem, Ouvir e partitura foram feitos em 2026-12-21: ver I27.) | I3, revisão | dono | 💤 |
| **P9** | **Medição dos downloads**: confirmar no GoAccess que `/baixar/github` aparece e lembrar que bots e pré-visualização de link inflam a contagem. Clique em link externo (GitHub direto, no JSON-LD e no `llms.txt`) não é medido | I5 | deploy rodando | 💤 |
| **P10** | **Restante da revisão do projeto inteiro** (issue #26, aberta): seção "Este site" (→ P6), `llms.txt` e `lastmod` por idioma/página, `hash` no nome do CSS/JS, Dockerfile com versão fixa e sem root, `preload` do vídeo do tema escondido, revisão também em `synchronize` | I24 | dono (nome, capturas, direitos) | 💤 |

## Como fechar uma pendência

1. Fazer o trabalho numa PR; revisão local no estilo do `vandame-bot` quando o app não estiver ativo no repositório.
2. Mover a linha para [roadmap-implementadas.md](./roadmap-implementadas.md) como um novo **I#** (ou anexar ao item de origem) e **apagar daqui**, deixando o número "fechada" só se alguém ainda o citar.
3. Atualizar o `README.md` se mudar o fluxo.
