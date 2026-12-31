"""Os dados da página Novidades: uma entrada por versão publicada, do mais novo para o mais antigo.

Curadoria à mão a partir do CHANGELOG.md do app (só o que a pessoa que usa o app percebe: nada de Código, Dependências ou Code Quality).
`tldr` e `itens` têm um texto por idioma (pt, en, es); as versões de teste fechado (1.3.3 e 1.3.4) não entram: a 1.3.5 cobre tudo desde a 1.3.2.
"""
VERSOES = [
    {
        "versao": "1.5.1",
        "data": "2026-12-31",
        "tldr": {
            "pt": "O Gravador ganha a opção de silenciar o celular enquanto grava: sem toques nem notificações na gravação, e tudo volta ao normal ao parar.",
            "en": "The Recorder gets an option to silence the phone while recording: no ringing or notifications during the take, and everything goes back to normal when you stop.",
            "es": "El Grabador gana la opción de silenciar el teléfono mientras graba: sin timbres ni notificaciones en la grabación, y todo vuelve a la normalidad al parar.",
        },
        "itens": {
            "pt": [
                'Na primeira vez que você toca em Gravar, o app pergunta se quer silenciar o celular enquanto grava. Se aceitar, liga o Não Perturbe só durante a gravação: ligações e notificações ficam mudas e não entram no áudio; o hino e o metrônomo continuam tocando. Ao parar, o celular volta como estava.',
                'Depois, a opção fica em Ajustes → Gravação, onde dá para ligar ou desligar. Ela precisa do acesso a Não Perturbe, concedido nos ajustes do Android.',
                'O rodapé da Biblioteca, com pacotes extras instalados, mostra o total de coleções e de hinos.',
            ],
            "en": [
                "The first time you tap Record, the app asks whether you want to silence the phone while recording. If you accept, it turns on Do Not Disturb only during the recording: calls and notifications are muted and stay out of the audio; the hymn and the metronome keep playing. When you stop, the phone goes back to how it was.",
                "Afterwards, the option lives in Settings → Recording, where you can turn it on or off. It needs Do Not Disturb access, granted in Android settings.",
                "The Library footer, with extra packs installed, shows the total number of collections and hymns.",
            ],
            "es": [
                "La primera vez que tocas Grabar, la app pregunta si quieres silenciar el teléfono mientras graba. Si aceptas, activa No molestar solo durante la grabación: las llamadas y notificaciones quedan en silencio y no entran en el audio; el himno y el metrónomo siguen sonando. Al parar, el teléfono vuelve a como estaba.",
                "Después, la opción queda en Ajustes → Grabación, donde puedes activarla o desactivarla. Necesita el acceso a No molestar, concedido en los ajustes de Android.",
                "El pie de la Biblioteca, con paquetes extra instalados, muestra el total de colecciones y de himnos.",
            ],
        },
    },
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
]
