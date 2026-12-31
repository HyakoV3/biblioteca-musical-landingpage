"""Os dados da página Novidades: uma entrada por versão publicada, do mais novo para o mais antigo.

Curadoria à mão a partir do CHANGELOG.md do app (só o que a pessoa que usa o app percebe: nada de Código, Dependências ou Code Quality).
`tldr` e `itens` têm um texto por idioma (pt, en, es); todas as versões do CHANGELOG entram, das mais novas às mais antigas (as 0.3.x são versões de teste).
"""
from novidades_dados_03x import VERSOES_03X
from novidades_dados_1x import VERSOES_1X
from novidades_modelo import versao

VERSOES = [
    versao("1.5.1", "2026-12-31",
        ("A opção de silenciar o celular ao gravar vai para Ajustes, e o app pergunta na primeira gravação se você quer ativá-la.",
         "The option to silence the phone while recording moves to Settings, and the app asks on your first recording whether you want it.",
         "La opción de silenciar el teléfono al grabar pasa a Ajustes, y la app pregunta en la primera grabación si la quieres activar."),
        [("Na primeira vez que você toca em Gravar, uma janela pergunta se quer silenciar o celular e as notificações enquanto grava (Ativar ou Agora não). A pergunta aparece uma vez só.",
          "The first time you tap Record, a dialog asks whether you want to silence the phone and notifications while recording (Turn on or Not now). It appears only once.",
          "La primera vez que tocas Grabar, una ventana pregunta si quieres silenciar el teléfono y las notificaciones mientras grabas (Activar o Ahora no). Aparece una sola vez."),
         ("A opção sai da tela do Gravador e fica em Ajustes → Gravação, com o interruptor do app. Ela precisa do acesso a Não Perturbe, concedido nos ajustes do Android, e fica travada enquanto você grava.",
          "The option leaves the Recorder screen and lives in Settings → Recording, with the app's switch. It needs Do Not Disturb access, granted in Android settings, and is locked while you record.",
          "La opción sale de la pantalla del Grabador y queda en Ajustes → Grabación, con el interruptor de la app. Necesita el acceso a No molestar, concedido en los ajustes de Android, y queda bloqueada mientras grabas.")]),
    versao("1.5.0", "2026-12-30",
        ("O Gravador ganha a opção de silenciar o celular enquanto grava.",
         "The Recorder gets an option to silence the phone while recording.",
         "El Grabador gana la opción de silenciar el teléfono mientras graba."),
        [("No Gravador, a opção Silenciar o celular enquanto grava liga o Não Perturbe só durante a gravação: ligações e notificações ficam mudas e não entram no áudio, e o hino e o metrônomo continuam tocando. Ao parar, o celular volta como estava. Vem desligada e precisa do acesso a Não Perturbe, concedido nos ajustes do Android.",
          "In the Recorder, the Silence the phone while recording option turns on Do Not Disturb only during the recording: calls and notifications are muted and stay out of the audio, and the hymn and the metronome keep playing. When you stop, the phone goes back to how it was. It is off by default and needs Do Not Disturb access, granted in Android settings.",
          "En el Grabador, la opción Silenciar el teléfono mientras graba activa No molestar solo durante la grabación: las llamadas y notificaciones quedan en silencio y no entran en el audio, y el himno y el metrónomo siguen sonando. Al parar, el teléfono vuelve a como estaba. Viene desactivada y necesita el acceso a No molestar, concedido en los ajustes de Android."),
         ("Correção: o rodapé da Biblioteca, com pacotes extras instalados, mostra o total de coleções e de hinos.",
          "Fix: the Library footer, with extra packs installed, shows the total number of collections and hymns.",
          "Corrección: el pie de la Biblioteca, con paquetes extra instalados, muestra el total de colecciones y de himnos.")]),
    {
        "versao": "1.4.0",
        "data": "2026-12-30",
        "tldr": {
            "pt": "O botão Voltar do Android fica mais previsível: volta uma tela e, na Biblioteca, pede dois toques para sair.",
            "en": "The Android Back button gets more predictable: it goes back one screen and, on the Library, asks for two taps to exit.",
            "es": "El botón Atrás de Android es más predecible: vuelve una pantalla y, en la Biblioteca, pide dos toques para salir.",
        },
        "itens": {
            "pt": [
                'O botão Voltar volta uma tela. Numa tela aberta direto, ele leva à Biblioteca em vez de fechar o app.',
                'Na Biblioteca, o primeiro toque em Voltar mostra "Toque em voltar de novo para sair"; o segundo, em até 2 segundos, sai.',
            ],
            "en": [
                "The Back button goes back one screen. On a screen opened directly, it takes you to the Library instead of closing the app.",
                'On the Library, the first Back tap shows "Press back again to exit"; the second, within 2 seconds, exits.',
            ],
            "es": [
                "El botón Atrás vuelve una pantalla. En una pantalla abierta directamente, lleva a la Biblioteca en lugar de cerrar la app.",
                'En la Biblioteca, el primer toque en Atrás muestra "Pulsa atrás otra vez para salir"; el segundo, en 2 segundos, sale.',
            ],
        },
    },
    {
        "versao": "1.3.6",
        "data": "2026-12-24",
        "tldr": {
            "pt": "O app passa a procurar pacotes novos com mais calma e ganha um botão para conferir na hora.",
            "en": "The app now checks for new packs less often and gets a button to check right away.",
            "es": "La app busca paquetes nuevos con más calma y gana un botón para comprobarlo al instante.",
        },
        "itens": {
            "pt": [
                'Botão "Verificar agora" em Ajustes > Conteúdo: consulta os pacotes na hora e diz numa linha se há novidade, se está tudo em dia ou se falta conexão.',
                "A consulta automática passa de 24 h para 48 h. Se ela falhar por falta de rede, o app tenta de novo na próxima abertura.",
            ],
            "en": [
                '"Check now" button in Settings > Content: looks for packs right away and tells you in one line whether there is something new, everything is up to date, or there is no connection.',
                "The automatic check goes from every 24 h to every 48 h. If it fails for lack of network, the app tries again the next time it opens.",
            ],
            "es": [
                'Botón "Comprobar ahora" en Ajustes > Contenido: busca paquetes al instante y dice en una línea si hay novedades, si todo está al día o si falta conexión.',
                "La comprobación automática pasa de 24 h a 48 h. Si falla por falta de red, la app lo intenta de nuevo la próxima vez que se abre.",
            ],
        },
    },
    {
        "versao": "1.3.5",
        "data": "2026-12-23",
        "tldr": {
            "pt": "Chegam os pacotes extras de hinos (Natal e Hinos tradicionais), com a origem e os direitos de cada obra à vista.",
            "en": "Extra hymn packs arrive (Christmas and Traditional hymns), with the source and rights of each work in plain sight.",
            "es": "Llegan los paquetes extra de himnos (Navidad e Himnos tradicionales), con el origen y los derechos de cada obra a la vista.",
        },
        "itens": {
            "pt": [
                "Pacotes extras de hinos para baixar: um cartão por pacote em Ajustes > Conteúdo, com baixar, atualizar e remover.",
                'A etapa "Quer baixar conteúdo?" do primeiro uso passa a oferecer os pacotes extras.',
                "A lista de hinos se organiza em coleções, num accordion, quando há mais de um pacote.",
                "Cada hino mostra o crédito e a situação de direitos da obra, na ficha e em Créditos.",
                "Hinos de coleção sem número não mostram mais o número.",
                'O contexto das gravações vem numa caixa com botão de copiar.',
            ],
            "en": [
                "Extra hymn packs to download: one card per pack in Settings > Content, with download, update and remove.",
                'The first-run "Want to download content?" step now offers the extra packs.',
                "The hymn list is grouped into collections, in an accordion, when there is more than one pack.",
                "Each hymn shows the work's credit and rights status, on its page and in Credits.",
                "Collection hymns without a number no longer show one.",
                "A recording's context comes in a box with a copy button.",
            ],
            "es": [
                "Paquetes extra de himnos para descargar: una tarjeta por paquete en Ajustes > Contenido, con descargar, actualizar y eliminar.",
                'El paso "¿Quieres descargar contenido?" del primer uso ahora ofrece los paquetes extra.',
                "La lista de himnos se organiza en colecciones, en un acordeón, cuando hay más de un paquete.",
                "Cada himno muestra el crédito y la situación de derechos de la obra, en su ficha y en Créditos.",
                "Los himnos de colección sin número ya no muestran número.",
                "El contexto de las grabaciones llega en una caja con botón de copiar.",
            ],
        },
    },
] + VERSOES_1X + VERSOES_03X
