"""Os dados da página Novidades: uma entrada por versão publicada, do mais novo para o mais antigo.

Curadoria à mão a partir do CHANGELOG.md do app (só o que a pessoa que usa o app percebe: nada de Código, Dependências ou Code Quality).
`tldr` e `itens` têm um texto por idioma (pt, en, es); as versões de teste fechado (1.3.3 e 1.3.4) não entram: a 1.3.5 cobre tudo desde a 1.3.2.
"""
VERSOES = [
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
