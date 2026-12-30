# Ideias: o que mudar no site para acompanhar o app

> Escrito em 2026-12-08 a partir do estado do app em `v0.3.42-rc42` (a `main` do app já tem a I-67, "Só a minha voz", que **ainda não está em nenhuma tag**).
> O site foi atualizado pela última vez em 2026-12-02, quando o app estava por volta da rc27 (política de 2 de dezembro de 2026).
> Fonte da verdade do app: [`docs/funcionalidades.md`](https://github.com/HyakoV3/biblioteca-musical/blob/main/docs/funcionalidades.md), `src-tauri/gen/android/app/src/main/AndroidManifest.xml` e `docs/apk-de-teste.md` (no repositório do app). Confira nelas antes de escrever; não confie só neste arquivo.
>
> Este arquivo é **só uma lista de trabalho** para quem for atualizar o site. Os textos moram em `i18n/pt.py`, `en.py` e `es.py` (as três línguas juntas, `python3 verificar_traducoes.py`); depois rode `python3 gerar.py` e commite o HTML gerado junto. A lista antiga de ideias do site (I14 a I18, sitemap, `llms.txt`, teste do carrossel) agora está mais abaixo, na seção "Ideias numeradas"; não foi mexida.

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

## P1. Estado da Google Play (`home.nota_play`, `home.fonte_titulo`, `home.fonte_texto`, `home.fonte_backup`) **(resolvido em 2026-12-18: app em produção; botão e selo da Google Play no site, PRs #38 e #40; o texto abaixo é o histórico)**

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

## Ideia: página "Apoie o projeto" (Pix e GitHub Sponsors)

- **Status:** rascunho **revisado** (2026-12-17; revisão técnica de um Opus 5 conferida contra o código), **com decisões parciais do responsável em 2026-12-18** (linha abaixo). **Só publicar depois** de o responsável fechar a questão dos direitos do conteúdo dos hinos (ver "Por que esperar"). A condição da resposta da Play já foi cumprida: o app está em produção na Play desde 2026-12-18 (conferido pelo link público da loja; o site já traz o botão da Google Play, PRs #38 e #40).
- **Decisões do responsável (2026-12-18):** (1) **página, não modal**; (2) a chave do Pix pode ser o **e-mail `contato@bibliotecamusical.app`** em vez da aleatória (ver "Chave por e-mail"); (3) a página abre com **ajuda com o tempo** (preparar músicas de domínio público e programar) e a parte do **dinheiro fica enxuta**. Prévia feita à mão, fora do repositório, com QR, chave e Sponsors de exemplo. **A condição "resposta da Play" já foi cumprida** (o app está em produção desde 2026-12-18); falta só a questão dos direitos do conteúdo dos hinos.
- **Origem:** o responsável, 2026-12-17: criar um link de apoio com **chave Pix aleatória**, **QR Code do Pix** e o link do **GitHub Sponsors**, para atender quem apoia do Brasil (Pix) e de fora (GitHub Sponsors). "Pode ser uma modal ou uma página mesmo, bibliotecamusical.app, qualquer coisa."
- **Prioridade:** P3 (acabamento), e **travada** pelo item "Por que esperar".

### O que se deseja
Um link discreto "Apoie o projeto" no **rodapé do site** (nunca no app nem na ficha da Play), levando a uma página (decidido: **página, não modal**) que abre com a **ajuda com o tempo** e só depois, e de forma enxuta, o dinheiro:
0. **Ajude com o seu tempo** (primeiro bloco, decidido em 2026-12-18): (a) **preparar músicas de domínio público**: transcrever ou revisar partituras (de preferência em MuseScore, que é o que o conversor lê) de hinos e canções livres de direitos, **sempre com a fonte e a prova de domínio público**, para entrarem nas bibliotecas do app; (b) **programar**: o código é aberto (corrigir erros, melhorar telas, testar em aparelhos diferentes). Dois caminhos de contato: as tarefas abertas no GitHub e `contato@bibliotecamusical.app`. Possíveis extras, a decidir: tradução dos textos do app e teste em aparelhos. Cuidado: a página **não aceita arquivos nem partituras sem prova de domínio público**; a triagem de direitos é do responsável, e a linguagem não pode sugerir que qualquer partitura serve.
1. **Pix (bloco enxuto, uma frase de contexto: "cobre o domínio, o servidor e os aparelhos de teste; não libera nada no app"):** o **QR Code** estático e dois botões de copiar: a **chave** (para "Pix com chave") e o **código "copia e cola"** (para "Pix copia e cola"). Quem abre a página no próprio celular não consegue escanear a tela; para ele, copiar é o caminho principal, e a página diz em que campo do banco colar cada um.
2. **GitHub Sponsors:** uma linha ("De fora do Brasil: GitHub Sponsors"), link externo, para quem apoia de fora do Brasil. **Só entra quando o perfil de Sponsors estiver ativo e aprovado** (exige cadastro com dados fiscais e bancários; confirmar que a conta/região está habilitada).
3. **Texto curto nas três línguas** (abertura: "O app é e continua gratuito"; evitar "feito por voluntários" se não for verdade no momento), em forma **positiva** (ver "Texto"): o app é e continua gratuito, a contribuição não libera nada e cobre domínio, servidor e aparelhos de teste.

### Leitura de Claude (marcada como tal)
- **Página, não modal** (confirmado na revisão): funciona sem JavaScript, tem endereço próprio para compartilhar e imprimir, e não pede tratamento de foco. Alternativas piores: seção `#apoie` na home (a mais barata, mas fica na página que todo mundo vê primeiro, contra o "discreto"), `<dialog>` (JS novo, sem URL) e página só em pt (quebra a paridade do `verificar_traducoes.py`).
- **Chave aleatória** não expõe CPF nem telefone. **O nome do titular aparece sempre** no app do banco do pagador (nome e CPF mascarado, do cadastro do Pix), seja qual for o texto do campo `59` do payload; pôr "BIBLIOTECA MUSICAL" no `59` só dá uma diferença visível na tela do pagador.
- **A chave não é segredo, mas fica no Git para sempre:** o repositório é público e o HTML gerado é commitado. Para chave aleatória isso não é risco de segurança; não escrevê-la neste roadmap é só higiene. Se a chave mudar, o QR e o HTML mudam (ver "Troca de chave").
- **Por que esperar:** o app lida com hinos de terceiros e a frase de direitos do conteúdo ainda está pendente de confirmação do responsável. Hoje o projeto é gratuito e sem anúncios; pedir dinheiro no site muda esse quadro. (Atualizado em 2026-12-18: a Play já aprovou e o app está em produção; o que falta aqui é só a questão dos direitos.)
- **GitHub Sponsors pesa pouco para este público** (músicos no Brasil pagam em Pix); o link é para quem está fora.
- **Fora do técnico:** doação a pessoa física pode ter ITCMD conforme o estado e entra na declaração do IR. O responsável deve saber antes.

### Texto (proposta, o responsável revisa)
- **Forma positiva**, porque a negativa ("não é pagamento pelo conteúdo dos hinos") chama atenção justamente para a questão de direitos pendente. Algo como: "O app é e continua gratuito. A contribuição não libera nada e ajuda a pagar o domínio, o servidor e os aparelhos de teste." E: "Não somos uma instituição; a contribuição não é dedutível."
- **Evitar palavras religiosas** ("oferta", "dízimo"): o rodapé afirma "Sem vínculo com nenhuma igreja" (`i18n/pt.py:84`).

### Chave por e-mail (ideia do responsável, 2026-12-18)
Em vez da chave aleatória, usar **`contato@bibliotecamusical.app`** como chave Pix, e **manter a aleatória cadastrada como reserva** (duas chaves apontam para a mesma conta; cada pessoa pode ter até 5).
- **Ganhos:** dá para **digitar** (36 caracteres de UUID viram um endereço conhecido); o banco mostra um e-mail que **bate com o domínio do site**, o que passa confiança; o payload fica menor (campo `26` com o e-mail, bem abaixo do limite de 99 caracteres) e o QR mais simples de ler e imprimir; **nada novo é exposto**, porque o e-mail já é público no rodapé (e o nome do titular aparece em qualquer chave).
- **LEMBRETE (pedido do responsável, 2026-12-18): quando entrar dinheiro, o primeiro uso é pagar o domínio por muitos anos (até o máximo do registrador, uns 10).** Ele sustenta a chave por e-mail, o site e o `contato@`; é o gasto que mais protege o projeto.
- **Domínio (decidido pelo responsável, 2026-12-18):** dependendo da entrada, **pagar uns 10 anos do domínio de uma vez** (confirmar o limite do `.app` no registrador), com renovação automática ligada e um e-mail de recuperação que não dependa do próprio domínio; o serviço da caixa `contato@` também precisa ficar pago e funcionando.
- **Riscos e cuidados:** (1) **se o domínio vencer**, quem registrar o endereço depois pode reivindicar a chave: manter a renovação automática do domínio e saber trocar a chave na página rápido (seção "Troca de chave"); a aleatória de reserva não tem esse risco; (2) o banco manda um **código de confirmação** para o e-mail ao registrar: a caixa precisa **receber**, não só encaminhar; (3) um pouco mais de spam no endereço de contato (já público, aumento pequeno); (4) no payload o e-mail entra **em minúsculas** e sem espaços.
- **No texto da página:** "Pix com chave: contato@bibliotecamusical.app" (a chave pode aparecer escrita, já que é pública); o botão "Copiar chave" e o QR continuam.
- **Onde muda neste card:** onde está "chave aleatória" (origem, leitura de Claude, campos do payload e `PIX_CHAVE` em `config.py`) vale agora "chave Pix" (e-mail ou aleatória).

### Pix estático (BR Code, padrão do Banco Central)
- **Campos:** `00`=`01`; `26` com `00`=`br.gov.bcb.pix` (minúsculo) e `01`=a chave Pix (o e-mail em minúsculas, ou a aleatória: UUID de 36 caracteres), no máximo 99 caracteres no total; `52`=`0000`; `53`=`986`; `58`=`BR`; `59` nome do recebedor (até 25); `60` cidade (até 15); `62` com `05`=`***` (estático sem identificador); `6304` + CRC. `01`=`11` é opcional no estático; **nunca** `12` (uso único). **Sem `54` (valor):** o pagador digita.
- **CRC16/CCITT-FALSE** (polinômio 0x1021, início 0xFFFF) sobre o payload inteiro **incluindo** `6304`, em 4 dígitos hexa **maiúsculos**.
- **Armadilhas:** acento ou ç em `59`/`60` (o tamanho deixa de bater e alguns bancos recusam: **ASCII, maiúsculo**); txid vazio, com espaço ou acima de 25; tamanho de campo com 1 dígito; CRC em minúsculas. O payload fica em torno de **150 caracteres** (com chave UUID, nome de até 25 e cidade de até 15) (o limite é 512).
- **QR:** correção de erro **M**, zona de silêncio de 4 módulos, sem micro-QR (`segno.make(payload, micro=False, error="m")`). **Módulos escuros sobre fundo branco fixo nos dois temas** (o site é escuro por padrão; QR invertido falha em muitos leitores; não usar `currentColor`).

### Perguntas em aberto
1. Quando publicar: depois da decisão sobre os direitos? (a resposta da Play já veio, em 2026-12-18)
2. Texto final da página (forma positiva acima), revisado pelo responsável.
3. O perfil do GitHub Sponsors existe? Se não, a página sai só com o Pix e `SPONSORS_URL` fica vazio.
4. Textos do `59` (nome) e `60` (cidade) do payload.
5. A página é **indexada** (sitemap e `llms.txt`) ou `noindex` e fora deles, para ficar realmente discreta?
6. O link "Apoie" aparece no rodapé das **páginas de política**? O app mostra `bibliotecamusical.app/privacidade` (como texto, sem link, em `CartoesSobre.svelte`) e a ficha da Play aponta para a política: risco baixo, mas o mais limpo é **não pôr o link no rodapé da política** por prudência, já que a ficha da Play aponta para a política (a aprovação já veio; a decisão agora é de estilo), ou ligá-lo por uma flag como a `INSTALACAO_LIBERADA` de `config.py`.
7. A seção **P6 ("Este site")** da política (pendente, em `roadmap-pendencias.md`) sai antes ou junto? Com o Pix, o recebedor passa a ver nome e CPF mascarado de quem doa: a política precisa dizer isso, que não se guarda nem publica em outro lugar e que não há lista de apoiadores sem consentimento.
8. **Troca de chave:** procedimento para regenerar o QR e o payload (ver abaixo).

### Impacto técnico (conferido no código do site)
- **`CAMINHOS` é um dict por idioma cujo valor é uma tupla `(home, política)` lida por posição** (`CAMINHOS[lang][0]` e `[1]`) (`config.py:17-21`; usos em `paginas.py:100`, `:140-141`, `layout.py:97`, `:133`, `:143`, `saidas.py:24`, `:31`). A página nova exige trocar a tupla por um dict (`{"home","politica","apoie"}`) ou acrescentar um 3º elemento, e ajustar todos os usos. **O `sitemap()` e o `LLMS` (texto fixo) não acrescentam a página sozinhos** (`saidas.py:6-36`): mexer neles, conforme a decisão de indexar. O hreflang sai de graça (`_hreflangs`, `layout.py:104-108`; `data-lang-*` do `lang.js` vêm de `Pagina.outras`). Corrigir a mensagem "6 páginas" (`gerar.py:2` e `:21`) e o README.
- **O `Dockerfile` copia cada pasta da raiz** (`Dockerfile:4-11`): sem `COPY apoie/ /usr/share/nginx/html/apoie/`, `/apoie/` dá 404 em produção (`/en/support/` e `/es/apoyo/` vão junto com `en/` e `es/`).
- **CI** (`ci.yml:45`): incluir `/apoie/ /en/support/ /es/apoyo/` na lista do curl. O passo "páginas batem com o gerar.py" roda sem dependências: **o `gerar.py` não pode importar `segno`** (quebraria o CI e a regra "só precisa de Python 3" do README). Proposta: o **QR sai de um script à parte** (como `preparar_midia.py` e `icones/atualizar_subset.py`), que usa `segno` e grava um SVG versionado; o `gerar.py` só monta o payload e confere o CRC com a stdlib, o que vira teste barato no CI.
- **Cache do SVG:** `.svg` leva `expires 30d` e `Cache-Control public` (`nginx.conf:53-57`). O nome do arquivo precisa levar **hash** (`pix-qr.<hash8>.svg`), como as capturas; senão uma troca de chave deixa visitantes até 30 dias com o QR velho.
- **CSP** (`seguranca.conf:7`): `script-src 'self'; style-src 'self'; img-src 'self'; form-action 'none'`. O botão de copiar vai em `js/copiar.js` (inline e `onclick` são bloqueados), carregado só nessa página: hoje `rodape(lang, com_video=False, com_carrossel=False)` monta a variável local `extra` com os `<script>` (`layout.py:139-143`), então a página nova acrescenta um parâmetro `com_copiar=False` que põe `js/copiar.js` nesse `extra` (`layout.py:140-141`). O QR como `<img src="/assets/...svg">` é permitido (`data:` não); inline `<svg>` também (como `svgs.icone()`), mas sem `style=` nem `<style>` dentro (confira o SVG do `segno`). Nenhuma chamada externa.
- **Clipboard:** `navigator.clipboard.writeText` exige contexto seguro e gesto do usuário (o clique basta); teste local por `http://IP-da-LAN` falha, use localhost ou produção. **Sem JS:** a chave e o código ficam em texto selecionável (`<code>` com `user-select: all`); os botões saem com `hidden` e o JS só os mostra se `navigator.clipboard` existir; "Copiado" numa região `aria-live="polite"`. O `Permissions-Policy` não bloqueia `clipboard-write`.
- **GitHub Sponsors:** link simples, `rel="noreferrer"` (o `Referrer-Policy: strict-origin-when-cross-origin` mandaria a origem), sem `target=_blank` (os links externos de hoje, como o do GitHub no rodapé, não têm `rel` nenhum, então este seria o primeiro com `noreferrer`); a política pode citar o GitHub como terceiro, como já faz para os downloads.
- **Acessibilidade:** reaproveitar `.btn` (alvo de 48 px) e o `:focus-visible` existente; CSS novo em rem, com px entre parênteses nos comentários; `alt` do QR descritivo, sem repetir a chave; a chave e o código rotulados (`<dt>`/`<dd>` ou `aria-describedby`) em vez de soletrados sem contexto.

### Troca de chave
Rodar o script (nova chave em `config.py`: `PIX_CHAVE`, `PIX_NOME`, `PIX_CIDADE`) para gerar o SVG com hash novo e o payload; `python3 gerar.py`; commitar o HTML e o SVG; remover o SVG antigo. O hash no nome evita o cache de 30 dias.

### Plano de implementação (enxuto)
1. **Script offline** (`pix_qr.py`): `payload(chave, nome, cidade)` e `crc16` só com stdlib; gera `assets/pix/qr.<hash8>.svg` com `segno`; imprime o payload. `SPONSORS_URL = None` em `config.py`.
2. **`config.py`:** `CAMINHOS` vira dict com `apoie` (`/apoie/`, `/en/support/`, `/es/apoyo/`); ajustar todos os usos.
3. **`paginas.py`:** `pagina_apoie(lang)` (QR por `<img>`, chave e código em `<code>`, botões ocultos, Sponsors só se `SPONSORS_URL`). **`layout.py`:** link no rodapé (por flag; fora das páginas de política, a decidir (pergunta 6)) e `rodape(..., com_copiar=True)` carregando `js/copiar.js`.
4. **`js/copiar.js` e `css/style.css`:** mostrar os botões, copiar, `aria-live`; caixa branca do QR; `.btn` reaproveitado.
5. **Textos** em `i18n/pt.py`, `en.py`, `es.py` (`apoie.*` e `site.nav_apoie`); `python3 verificar_traducoes.py`.
6. **`saidas.py`:** sitemap e `LLMS` conforme a decisão de indexar.
7. **Infra e docs:** `Dockerfile` (`COPY apoie/`), `ci.yml:45` e uma conferência de CRC no CI (stdlib); `gerar.py` e README ("6 páginas" vira 9).
8. **Política:** seção "Este site" (P6) com os dados que chegam pelo Pix e pelo GitHub, e a data `ATUALIZADO`.
9. **Verificação:** `python3 gerar.py` e `git diff`; `docker build` e `run`, curl nas 3 rotas e no SVG; navegador com JS ligado e desligado, tema claro e escuro, só teclado e leitor de tela; escanear e colar em 2 ou 3 bancos; DevTools sem nenhuma requisição externa.

### Critérios de aceitação (propostos)
- O link "Apoie" aparece só no rodapé do site nas três línguas (e, se a pergunta 6 for decidida assim, **não** no rodapé da política); não há link no app nem na ficha da Play.
- O payload passa na conferência de CRC no CI; o QR e o "copia e cola" foram testados em pelo menos 2 bancos.
- O QR é escuro sobre branco nos dois temas; o SVG tem hash no nome.
- A página funciona com JS desligado (chave e código selecionáveis, botões ocultos); o botão tem rótulo, foco visível e alvo de 48 px; o "Copiado" é anunciado ao leitor de tela.
- `/apoie/`, `/en/support/` e `/es/apoyo/` dão 200 na imagem do nginx; nenhum `style=` nem script inline; nenhuma requisição externa; a CSP segue estrita; `verificar_traducoes.py` passa.
- O texto está na forma positiva nas três línguas e a política (P6) cita os dados que chegam pelo Pix.
- A abertura traz a ajuda com o tempo (músicas de domínio público e programação) com a exigência de fonte e prova de domínio público, e o bloco do dinheiro é curto.
- Só é mesclada depois da decisão sobre os direitos (a resposta da Play já veio).

## Ideias numeradas (I14–I18, vindas do antigo `roadmap-ideias.md`)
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

## O que **não** mudar

- **Nada de iOS.** O app tem build iOS sem assinatura no CI, mas não há conta Apple paga nem distribuição; o site não deve sugerir iPhone.
- **Nada de promessa de funcionalidade só rascunhada** no roadmap do app: laço com velocidade progressiva (I-66), contagem e clique durante o hino (I-68), mashup (I-59), player de músicas à parte (I-63), letras em português do pacote de exemplo (I-44).
- **Sem rastreadores, sem CDN, sem fontes externas:** manter a CSP e o "Sem anúncios, sem conta, sem rastreadores".

## Ordem sugerida

1. P1 da política e do estado da Play (o estado da Play está resolvido desde 2026-12-18; a P1 da política segue).
2. Esperar a **rc43** (que leva o "Só a minha voz") e então: capturas e vídeo novos, cartões de recursos novos (P2).
3. P3 e a limpeza dos números.
