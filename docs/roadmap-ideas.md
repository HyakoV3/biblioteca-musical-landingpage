# Ideias: o que mudar no site para acompanhar o app

> Escrito em 2026-12-08 a partir do estado do app em `v0.3.42-rc42` (a `main` do app já tem a I-67, "Só a minha voz", que **ainda não está em nenhuma tag**).
> O site foi atualizado pela última vez em 2026-12-02, quando o app estava por volta da rc27 (política de 2 de dezembro de 2026).
> Fonte da verdade do app: [`docs/funcionalidades.md`](https://github.com/HyakoV3/biblioteca-musical/blob/main/docs/funcionalidades.md), `src-tauri/gen/android/app/src/main/AndroidManifest.xml` e `docs/apk-de-teste.md` (no repositório do app). Confira nelas antes de escrever; não confie só neste arquivo.
>
> Este arquivo é **só uma lista de trabalho** para quem for atualizar o site. Os textos moram em `i18n/pt.py`, `en.py` e `es.py` (as três línguas juntas, `python3 verificar_traducoes.py`); depois rode `python3 gerar.py` e commite o HTML gerado junto. A lista antiga de ideias do site continua em [`roadmap-ideias.md`](./roadmap-ideias.md) (I14 a I18, sitemap, `llms.txt`, teste do carrossel); não foi mexida.

> Legenda (prioridade **só deste arquivo**, não confundir com P1–P10 de `roadmap-pendencias.md`): **P1** = o site está errado ou incompleto de um jeito que engana; **P2** = recurso novo que merece aparecer; **P3** = acabamento.
>
> **Feito em 2026-12-08 (I20 em [roadmap-implementadas.md](./roadmap-implementadas.md), PR #22):** P1 da política (permissões, diagnóstico, filtro de ruído, escolhas por hino, data), e os cartões de karaokê e gravador com pulo de parte, laço e filtro de ruído. **Continua aberto aqui:** estado da Google Play, "Como instalar", "Só a minha voz", capturas e vídeo novos (depois da rc43), cartões de recursos novos, números e promessas, e o P3.

---

## P1. A política de privacidade precisa continuar verdadeira

A regra do README: se o app mudou o que coleta, envia ou pede, a política muda **antes** da versão sair. Itens para conferir e corrigir (chaves `politica.*`), e mudar a data `ATUALIZADO` (hoje "2 de dezembro de 2026") quando mexer:

1. **Permissões do Android (`politica.4`).** O manifesto do app hoje tem estas permissões: `INTERNET`, `RECORD_AUDIO`, `MODIFY_AUDIO_SETTINGS`, `POST_NOTIFICATIONS`, `WAKE_LOCK`, `FOREGROUND_SERVICE`, **`FOREGROUND_SERVICE_MEDIA_PLAYBACK`** e **`FOREGROUND_SERVICE_MICROPHONE`**. A política cita só `FOREGROUND_SERVICE`, `POST_NOTIFICATIONS` e `WAKE_LOCK` no item do serviço em primeiro plano. Acrescentar as duas `FOREGROUND_SERVICE_*` com o motivo: tocar o hino com a tela apagada (mídia) e gravar com a tela apagada (microfone). A Play Console pede essa declaração, então o texto tem de bater com ela.
2. **Diagnóstico de som (`politica.2.b.1.li.5` e `politica.5.b.1`).** O texto diz que o resultado guarda "números e dados do aparelho (modelo, versão do Android, volume de mídia)". O diagnóstico agora também mede e registra **memória** (RAM livre e a queda dela durante o teste, memória do app e do JavaScript, avisos de pouca memória do Android) e a **saída de áudio** em uso. Continua sem áudio e sem envio, mas a frase precisa listar isso para não ficar curta. Conferir a lista real dos campos no app antes de escrever (`src/lib/diagnosticoSom*.ts` e `diagnosticoMemoria.ts`, no repositório do app).
3. **Filtros de ruído do Gravador.** O app tem três filtros (o do Android, o RNNoise e o GTCRN) que rodam **no próprio aparelho**, com o modelo dentro do app. Conferir (em `docs/licencas-de-terceiros.md` e `docs/funcionalidades.md` do app) que nenhum baixa nada; se for assim, basta citar na seção "O que fica só no seu aparelho" que o filtro de ruído processa o áudio no aparelho. Se algum dia baixar modelo, mexe em `politica.3`.
4. **Frase "A única coisa que usa a internet é o download opcional"** (`home.priv_texto`, `politica.3.b.1`): continua verdadeira hoje (hinário, partituras e sons, só no repositório `biblioteca-musical-pacotes`). Só reconferir se algo novo entrar no app antes da publicação.
5. **Preferências guardadas no aparelho (`politica.2.b.1.li.1`).** A lista "tema, idioma, instrumento escolhido, tamanho da letra e semelhantes" continua certa. O app passou a guardar também escolhas **por hino** (por exemplo a voz em destaque do "Só a minha voz", até 200 hinos), sempre só no aparelho. Não exige mudança, mas dá para acrescentar "e a escolha de vozes de cada hino".

## P1. Estado da Google Play (`home.nota_play`, `home.fonte_titulo`, `home.fonte_texto`, `home.fonte_backup`)

- Hoje o site diz: "Em breve na Google Play (teste fechado em andamento). Por enquanto, o APK está nos releases do GitHub."
- O responsável disse em 2026-12-08 que **já criou o pacote no console Android**. **Perguntar a ele** o que isso significa na prática (teste fechado ativo? aprovado? já em produção? link público do app?) e só então reescrever. **Não afirmar** "disponível na Play" sem confirmação: no nosso registro o teste fechado do rc23 tinha aprovação **não confirmada**.
- Quando houver link da Play: botão "Baixar na Google Play" ao lado do botão do GitHub (cuidado com as regras de marca do selo "Disponível no Google Play" e com a CSP e a política: um link simples não envia dado; a imagem do selo deve ser servida do próprio site, sem CDN).
- O bloco "Escolha uma fonte e fique nela" (APK do GitHub e Play assinados com chaves diferentes) continua valendo e fica ainda mais importante quando a Play sair. Manter o aviso de backup das gravações.

## P1. "Como instalar" e a versão

- Passo 1 diz "Baixe o APK do release mais recente no GitHub". Os lançamentos do app saem como **pré-lançamento** (tag `-rcN`, hoje `v0.3.42-rc42`), e o botão aponta para a lista `/releases` (nginx `/baixar/github`), que mostra pré-lançamentos. Conferir se o texto ainda faz sentido ("o mais recente da lista") e se vale citar que existe APK, AAB e um `.ipa` **sem assinatura** (o iOS não é instalável pelo público; **não** prometer iOS no site).
- Passo 3 ("Ajustes → Conteúdo, baixe o hinário e as partituras do seu instrumento") continua certo: o cartão **Conteúdo** existe, só que agora é um entre vários cartões, cada um com um assunto.
- Não pôr número de versão fixo no site (envelhece). Se quiser mostrar, ler do release.

## P2. Recursos que o site não menciona (`home.rec.*`, `home.sub`, `site.descricao`, `site.titulo`)

O site mostra 6 recursos (letra com karaokê, partitura por instrumento, sons gravados, afinador, metrônomo, gravador). O app tem bem mais, e parte é diferencial. Sugestão de **novos cartões ou frases**, sem inchar a página (os ícones vêm do `icones/subset.json`; cada ícone novo exige rodar `icones/atualizar_subset.py` com internet):

| Recurso do app | Onde conferir no app | Ideia de texto (pt-BR) |
|---|---|---|
| **Pular de parte e repetir um trecho** (laço): botões Parte anterior e Próxima parte no player e no miniplayer; "Marcar início" e "Marcar fim" repetem o trecho sem emenda | `docs/funcionalidades.md` ("Ouvir") | "Pule entre introdução, vez 1, vez 2 e final, ou repita só o trecho que você está ensaiando, sem emenda." |
| **Só a minha voz** (depende da próxima tag, ver aviso no topo) | idem ("Só a minha voz") | "Destaque a sua voz (soprano, contralto, tenor ou baixo) ou tire só ela, e o app lembra a escolha em cada hino." |
| **Vozes com instrumento próprio e volume por voz** | idem ("Vozes") | pode virar uma frase no cartão "Sons gravados" |
| **Filtro de ruído no Gravador** (3 opções, processadas no aparelho) | idem ("Gravador") | "Reduza o ruído da gravação, tudo no seu aparelho." |
| **Diagnóstico de som** (testa se o som sai e o microfone ouve; gera um relatório em números para compartilhar) | idem ("Diagnóstico de som") | "Em aparelho com problema de som, um teste mostra onde está o defeito. O relatório só tem números." |
| **Saída de áudio** (alto-falante, fone, USB-C, Bluetooth, com modos de buffer) | `docs/saida-de-audio.md` (app) | linha curta, é para quem tem som com atraso |
| **Modo leve** para celular modesto | `docs/funcionalidades.md` | "Tem um modo leve para aparelhos mais simples." |
| **Aparência**: automático, claro, escuro e alto contraste, com 3 estilos (Normal, Pergaminho, Marinho e ouro) | idem ("Aparência") | uma frase de acessibilidade, que combina com `site.rodape` |
| **Controles na notificação** e **tela ligada** | idem | citar junto do "continua tocando com a tela apagada" |
| **Notas e oitavas** (Dó Ré Mi ou C D E; Lá4 ou Lá3) | idem | uma frase |

Também: a descrição do site (`site.descricao`) e o título (`site.titulo`) falam "hinário com letra, partitura, afinador e metrônomo". Avaliar acrescentar "gravador" e "laço de trecho" (cuidado com o limite de caracteres do `<title>` e da meta description, e com `og:description`).

## P2. Capturas de tela e vídeo desatualizados (`assets/capturas`, `assets/video`, `home.cap.*`, `home.video_desc`)

As imagens vieram de uma versão anterior do app. Mudou **visualmente**:
- **Ajustes** foi reorganizado: um assunto por cartão (Idioma, Notas e oitavas, Aparência, Conteúdo, Saída de áudio, Diagnóstico de som, Modo leve, Gravação, Versão e estado, Sobre, Créditos e licenças), com a Troca rápida dentro de Aparência e explicações atrás do ⓘ.
- **Player** ganhou os botões de **Parte anterior e Próxima parte**, o **laço de trecho** (Marcar início e fim, faixa na barra e no miniplayer) e o bloco **Só a minha voz** (entre "Andamento e Tom" e o cartão Vozes, só em hino com mais de uma voz).
- **Afinador** tem a faixa "afinado" maior, com cor por proximidade, e o "Qual nota é essa?" mais suave.
- **Gravador** ganhou a escolha de Reduzir ruído e organização das gravações.
- Há também o tema **Pergaminho** e o **Marinho e ouro** (a captura clara atual é do tema normal).

Fazer uma rodada nova de capturas (3 idiomas, escuro e claro), no fluxo do `preparar_midia.py`, **depois** da rc43 (que levará o "Só a minha voz"), e regravar o vídeo com o laço e o pulo de parte. O texto `home.video_desc` ("lista de hinos, a abertura de um hino, a letra com o destaque do karaokê... e a aba da partitura") deve passar a citar o que o vídeo novo mostrar. Atenção: `home.cap.*.alt` e a `og:image` (`site.og_alt`) também descrevem as telas.

## P2. Números e promessas que o site pode afirmar (só se conferidos)

- **Hinário completo:** o app já traz os **480 hinos** (hinário publicado no repositório de pacotes, em português; partituras dos 7 tons), mas **não** os coros 1 a 6 nem algumas letras pendentes. Antes de falar "480 hinos" no site, conferir `docs/pacote-do-hinario.md` e `docs/roadmap-pendencias.md` do app e a situação de **direitos** do conteúdo (o site já diz "sem vínculo com nenhuma igreja ou instituição"; a licença e a procedência dos hinos têm uma pesquisa própria no app, `docs/ideia-dominio-publico.md`, que **não** conclui que todo o hinário esteja em domínio público). **Não** escrever "domínio público" para o hinário completo; o que está provado é só o pacote de exemplo (5 hinos). O texto atual evita isso; mantenha assim.
- **"Código aberto (MIT)"** (`home.prova.1`): conferir que a licença do repositório do app continua MIT.
- **"Funciona sem internet depois de baixar o conteúdo"** (`home.prova.3`): continua verdadeiro.
- **Idiomas:** o app está em português, inglês e espanhol; o site também. Sem mudança.

## P3. Acabamento e coerência

- **`llms.txt`, `sitemap.xml`:** a lista antiga de ideias (I14, I15) já cobre `lastmod` real e `hreflang`. Quando mexer nos textos, regenerar (o `gerar.py` faz) e revisar o `lastmod`.
- **Política em inglês e espanhol:** toda mudança de P1 vale nas três línguas; o `verificar_traducoes.py` só garante as chaves, não a qualidade. Reler as traduções de `permissões` e `diagnóstico`.
- **Rodapé e contato:** `contato@bibliotecamusical.app` precisa continuar com a caixa existente (conferir com o responsável antes de divulgar, como diz o README).
- **Mencionar o repositório do app e as licenças de terceiros** (sons, RNNoise, GTCRN, ícones): o app tem a tela "Créditos e licenças". O site pode ter uma linha de créditos ou um link para `docs/licencas-de-terceiros.md` do repositório do app.
- **Aviso de idioma e Search Console** (I17 da lista antiga): segue pendente, não depende do app.

## O que **não** mudar

- **Nada de iOS.** O app tem build iOS sem assinatura no CI, mas não há conta Apple paga nem distribuição; o site não deve sugerir iPhone.
- **Nada de promessa de funcionalidade só rascunhada** no roadmap do app: laço com velocidade progressiva (I-66), contagem e clique durante o hino (I-68), mashup (I-59), player de músicas à parte (I-63), letras em português do pacote de exemplo (I-44).
- **Sem rastreadores, sem CDN, sem fontes externas:** manter a CSP e o "Sem anúncios, sem conta, sem rastreadores".

## Ordem sugerida

1. P1 da política e do estado da Play (confirmar com o responsável o que "pacote criado" significa).
2. Esperar a **rc43** (que leva o "Só a minha voz") e então: capturas e vídeo novos, cartões de recursos novos (P2).
3. P3 e a limpeza dos números.
