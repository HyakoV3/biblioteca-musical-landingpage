# Roadmap: pendências (P1–P9)

> **Pendência** = coisa já decidida, ou já prometida, que não foi entregue. Ideia sem decisão do dono está em [roadmap-ideias.md](./roadmap-ideias.md); o que já virou código, em [roadmap-implementadas.md](./roadmap-implementadas.md). Atualizado em 2026-12-02.

| # | Pendência | Veio de | Depende de | Urgência |
|---|---|---|---|---|
| **P1** | **Capturas e vídeos no tema claro, o que falta.** As **capturas claras em pt** já estão no ar (as 6 telas, vindas das capturas antigas do Play, com a barra de status em horários diferentes, 6:50 a 6:52). Falta: **(a)** capturas claras em **en e es** (12 PNG em `capturas/<en|es>/claro/`, 9:41); **(b)** refazer as claras de pt com 9:41 (opcional); **(c)** os **3 vídeos claros** (`video/demo-<idioma>-claro.mp4`, mesmo roteiro e momentos dos escuros). Enquanto faltarem, en e es e o vídeo ficam sempre escuros (a versão clara só vale se vier do mesmo idioma da escura). O pedido está no `HANDOFF-landingpage.md` (fora do repositório, na pasta de trabalho das mídias). Depois: `python3 preparar_midia.py <pasta>`, `python3 gerar.py` e uma PR só com as mídias | I2, I3, I13 | outro prompt (emulador) | ⚠️ Em en, es e no vídeo o botão de tema ainda não muda nada |
| **P2** | **Selo oficial e link da Google Play** (`https://play.google.com/store/apps/details?id=app.bibliotecamusical`, hoje 404). Quando o app for publicado: conferir que dá 200, trocar "Em breve na Google Play" pelo selo do Partner Marketing Hub (sem alterar cor/layout, altura mínima 28 px, espaço livre de 1/4), deixar o APK do GitHub como opção secundária, atualizar JSON-LD e `llms.txt` | proposta | app publicado em produção | 💤 |
| **P3** | **Botão do teste fechado** em dois passos ("entre no grupo" e "baixe pelo link do teste"). O teste fechado só aceita lista de e-mails ou Google Group; precisa de um **Google Group de entrada livre**. Ajuda também nos 12 testadores por 14 dias | proposta | dono criar o grupo | 💤 |
| **P4** | **Link do YouTube** em cada idioma (link simples, sem iframe). Os títulos e as descrições já foram escritos (pt, en, es); falta o dono publicar os vídeos e mandar as URLs | proposta | dono | 💤 |
| **P5** | **Verificação de desenvolvedor do Android** (a revisão cita vigência no Brasil desde 30/09/2026 e global em 2027, **a confirmar**) e o que isso muda nos passos de instalação da página ("permita apps desconhecidos"). Pode exigir cadastrar a chave de envio no Play Console. Fonte: <https://developer.android.com/developer-verification/guides> | revisão | conferir as datas | ⚠️ Os passos de instalação podem ficar desatualizados |
| **P6** | **Seção "Este site" na política de privacidade**: a política diz "Vale para o app", mas o site guarda IPs nos logs do nginx e do proxy. Falta dizer o que (logs, prazo de guarda, `localStorage` só para tema e idioma) e usar `--anonymize-ip` no GoAccess | revisão | **dono decidir o prazo de guarda dos logs** | ⚠️ A promessa de privacidade do site precisa ser verdadeira também para o site |
| **P7** | **Confirmar o texto "sem vínculo com nenhuma igreja ou instituição"** (está em todas as páginas; o projeto se chamava BibliotecaMusical-CCB) | I6 | dono | 💤 |
| **P8** | **Conferir o vídeo e a descrição em texto**: o vídeo mostra "Carregando a partitura…" por um instante, e a descrição fala em lista, letra e partitura (não cita o gravador). Publicar o **SHA-256 do certificado** e o `SHA256SUMS` do APK na página | I3, revisão | dono | 💤 |
| **P9** | **Medição dos downloads**: confirmar no GoAccess que `/baixar/github` aparece e lembrar que bots e pré-visualização de link inflam a contagem. Clique em link externo (GitHub direto, no JSON-LD e no `llms.txt`) não é medido | I5 | deploy rodando | 💤 |

## Como fechar uma pendência

1. Fazer o trabalho numa PR; revisão local no estilo do `vandame-bot` quando o app não estiver ativo no repositório.
2. Mover a linha para [roadmap-implementadas.md](./roadmap-implementadas.md) como um novo **I#** (ou anexar ao item de origem) e **apagar daqui**, deixando o número "fechada" só se alguém ainda o citar.
3. Atualizar o `README.md` se mudar o fluxo.
