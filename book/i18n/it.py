"""Italian edition of the book. Used by build_book.py --lang it.

STRINGS maps the English text in build_book.py to its translation; the other
tables translate the data in patterns.py."""

TITLE = 'Modelli per pirografia'
SUBTITLE = '65 modelli di pirografia ombreggiati con una guida passo dopo passo per ogni disegno'
TAGLINE = 'Guida per principianti · Pagine di esercizi · Da facile ad avanzato · Disegni bonus gratuiti da stampare'

LEVELS = {'Easy': 'Facile', 'Medium': 'Intermedio', 'Advanced': 'Avanzato'}

LEVEL_INFO = {'Easy': {'time': '1 - 2 ore',
          'size': '15 - 20 cm',
          'intro': 'Contorni chiari e ombreggiature semplici. Inizia da qui, anche se hai già pirografato: '
                   'questi modelli sono il modo migliore per capire come si comporta la tua penna.'},
 'Medium': {'time': '2 - 4 ore',
            'size': '20 - 25 cm',
            'intro': 'Più texture e più toni. Userai insieme tratti tirati, tratteggio e puntinato sullo '
                     'stesso pezzo.'},
 'Advanced': {'time': '4 - 8 ore o più',
              'size': '25 - 30 cm',
              'intro': 'Dettagli ricchi e tutta la gamma dei toni, dal bianco al marrone scuro. Prenditi il '
                       'tuo tempo e lavora in più sessioni.'}}

KINDS = {'fur': {'nibs': 'Punta da scrittura (sfera), punta per sfumare, piccola punta a coltello',
         'tech': 'Tratti tirati, strati, ombreggiatura morbida',
         'steps': ['Trasferisci il contorno, gli occhi, il naso e qualche linea che indica la direzione del '
                   'pelo.',
                   'Pirografa prima occhi e naso con la punta da scrittura a calore medio. Lascia in ogni '
                   'occhio un puntino di legno nudo come riflesso.',
                   'Pirografa il pelo con brevi tratti tirati nella direzione in cui cresce. Inizia dalle '
                   'zone più scure (intorno agli occhi, sotto il mento, dentro le orecchie) e lancia il '
                   "tratto verso l'esterno.",
                   'Scurisci le ombre aggiungendo altri strati di tratti, non alzando il calore.',
                   'Finisci con una passata leggera della punta per sfumare sul lato in ombra per amalgamare '
                   'tutto.']},
 'feathers': {'nibs': 'Punta da scrittura (sfera), punta a coltello, punta per sfumare',
              'tech': 'File di piume, linee sottili, ombreggiatura a strati',
              'steps': ["Trasferisci il contorno, l'occhio, il becco e i bordi dei principali gruppi di "
                        'piume.',
                        "Pirografa prima occhio e becco. Lascia nell'occhio un riflesso di legno nudo.",
                        'Lavora una fila di piume alla volta. Ogni piuma è più scura alla base, dove passa '
                        'sotto la piuma successiva.',
                        'Aggiungi le barbe sottili con la punta a coltello, inclinate dal centro di ogni '
                        "piuma grande verso l'esterno.",
                        'Rafforza le ombre dove le ali incontrano il corpo e sotto la testa con qualche '
                        'strato in più.']},
 'wings': {'nibs': 'Punta da scrittura (sfera), punta per sfumare',
           'tech': 'Contorni, venature sottili, puntinato',
           'steps': ['Trasferisci il corpo, i bordi delle ali e le venature principali.',
                     'Pirografa i contorni con una linea media e costante. Fai le venature più sottili e più '
                     'chiare.',
                     "Pirografa la stessa parte su entrambe le ali una dopo l'altra (gira la tavoletta), "
                     'così i due lati sono uguali.',
                     'Riempi i disegni delle ali con puntinato o ombreggiatura morbida. Lascia ampie zone '
                     'nude per il contrasto.',
                     'Pirografa il corpo per ultimo, con cerchietti o brevi tratti per una texture '
                     'vellutata.']},
 'flower': {'nibs': 'Punta da scrittura (sfera), punta per sfumare',
            'tech': 'Ombra dei petali, sfumature, tratto',
            'steps': ['Trasferisci i contorni dei petali, delle foglie e dello stelo.',
                      'Pirografa tutti i contorni con una linea leggera e regolare.',
                      'Ombreggia ogni petalo più scuro alla base e dove passa sotto un altro petalo, '
                      'sfumando verso il bordo.',
                      'Lascia un sottile bordino nudo lungo i margini arricciati dei petali: così sembrano '
                      'catturare la luce.',
                      'Aggiungi per ultime le venature delle foglie con tratti rapidi e leggeri dalla '
                      "nervatura centrale verso l'esterno."]},
 'mandala': {'nibs': 'Punta da scrittura (sfera), punta per sfumare',
             'tech': 'Tratto regolare, puntinato, ombreggiatura ripetuta',
             'steps': ['Trasferisci con cura. Segna il centro e controlla che i cerchi siano rotondi.',
                       'Pirografa prima tutti i contorni con la stessa impostazione di calore, così ogni '
                       'linea ha lo stesso spessore.',
                       "Lavora dal centro verso l'esterno e gira la tavoletta per ogni sezione. Tieni la "
                       'mano sempre nella stessa posizione comoda.',
                       'Ombreggia le ripetizioni un anello alla volta, così ogni ripetizione di un anello è '
                       'uguale.',
                       'Usa il puntinato per gli sfondi e riserva i toni più scuri solo agli spazi più '
                       'profondi.']},
 'scales': {'nibs': 'Punta da scrittura (sfera), punta per sfumare',
            'tech': 'Ombra delle squame, contorni, sfumature',
            'steps': ['Trasferisci il contorno e le file principali di squame o placche.',
                      'Pirografa i contorni con una linea media.',
                      'Ombreggia ogni squama o placca più scura su un bordo e più chiara al centro. Usa '
                      'sempre lo stesso lato.',
                      'Procedi lungo il corpo per file, così la luce arriva sempre dalla stessa direzione.',
                      'Scurisci le zone dove il corpo gira o passa sotto qualcosa.']},
 'scene': {'nibs': 'Punta da scrittura (sfera), punta per sfumare, punta a coltello',
           'tech': 'Profondità, puntinato, tratteggio, texture della corteccia',
           'steps': ['Trasferisci le forme principali: edifici, alberi, orizzonte e sentiero o acqua.',
                     'Pirografa prima ciò che è più vicino, con le linee più decise e più dettagli.',
                     'Pirografa le cose lontane più chiare e con meno dettagli. È questo che dà profondità a '
                     'una scena.',
                     'Pirografa il cielo con un puntinato leggero e lascia luna, stelle e finestre '
                     'illuminate in legno nudo.',
                     'Usa tratti tirati verticali per la corteccia e linee orizzontali con piccole '
                     "interruzioni per l'acqua."]},
 'figure': {'nibs': 'Punta da scrittura (sfera), punta per sfumare',
            'tech': 'Pieghe del tessuto, ombreggiatura morbida, tratteggio',
            'steps': ['Trasferisci il contorno della figura, il viso e le pieghe principali.',
                      'Pirografa il viso molto leggermente. Un viso sta meglio con poche linee e '
                      "un'ombreggiatura morbida.",
                      'Pirografa le pieghe con tratti lunghi che seguono il tessuto: scuro nella parte '
                      'profonda di ogni piega, chiaro sulla parte in rilievo.',
                      'Costruisci lentamente le zone più scure con diversi strati leggeri.',
                      'Completa lo sfondo per ultimo, tenendolo più chiaro della figura.']},
 'object': {'nibs': 'Punta da scrittura (sfera), punta per sfumare, punta a coltello',
            'tech': 'Riflessi, tratteggio incrociato, texture',
            'steps': ['Trasferisci i contorni e segna dove vanno i riflessi con una leggera X a matita '
                      '(resteranno nudi).',
                      'Pirografa i contorni con una linea media.',
                      'Ombreggia ogni oggetto dal lato più scuro verso il riflesso.',
                      'Usa il tratteggio incrociato per le ombre più profonde e lascia i riflessi in legno '
                      'nudo.',
                      'Aggiungi per ultimi i piccoli dettagli di texture (venatura, setole, crepe).']},
 'nature': {'nibs': 'Punta da scrittura (sfera), punta per sfumare',
            'tech': 'Tratti di texture, puntinato, ombreggiatura',
            'steps': ['Trasferisci le forme principali.',
                      'Pirografa i contorni con una linea leggera e regolare.',
                      'Ombreggia le parti inferiori e le zone rivolte dalla parte opposta alla luce.',
                      "Aggiungi la texture: linee di corteccia, puntini di muschio e colpetti per l'erba.",
                      "Controlla l'equilibrio da lontano e scurisci solo dove serve più profondità."]},
 'frame': {'nibs': 'Punta da scrittura (sfera), punta per sfumare, punta per calligrafia (facoltativa)',
           'tech': 'Linee ornamentali, puntinato, scritte',
           'steps': ['Trasferisci la cornice. Scrivi a matita al centro il tuo nome, una data o una frase e '
                     'controlla gli spazi.',
                     'Pirografa prima i contorni della cornice, girando la tavoletta mentre procedi.',
                     'Ombreggia la cornice: più scura dove le volute si arrotolano, chiara sulle parti in '
                     'rilievo.',
                     'Pirografa la scritta per ultima con la punta da scrittura a calore medio, lentamente e '
                     'in modo uniforme.',
                     'Cancella i segni di matita quando il legno si è raffreddato.']}}

TITLES = {'27cbe356': 'Falco pescatore su un ramo',
 '86828dcc': 'Scoiattolo con la ghianda',
 'd10bf0aa': 'Baita sotto la neve',
 'f09e33b6': 'Colibrì e campanula',
 '0c14dec0': "Monarca sull'asclepiade",
 '8a4b42d0': 'Mandala nodo di loto',
 'a7c2c4e1': 'Cane fedele',
 '2690b217': 'Cervo dalla coda bianca',
 'b9c4ac84': 'Farfalla raggiante',
 '3f754877': 'Tartaruga verde',
 'fef879c6': 'Veliero',
 '05a79c53': 'Sentiero nel bosco',
 '80640ccf': 'Bisonte americano',
 'ef999a47': "Spirito dell'albero",
 '493958de': 'Sirena',
 'a1036ca0': 'Libellula stellata',
 '0a110fc7': 'Lepre americana',
 '45004706': 'Porcospino sul tronco',
 '5abb9349': 'Muso di volpe',
 '6ba6ccf2': 'Cardinale sul corniolo',
 '1b147579': 'Procione sul ceppo',
 '5a15a3d6': 'Mandala sole e luna',
 'e96ccc9e': 'Lupo sulla roccia',
 '4a0450b7': 'Anatra sposa sullo stagno',
 'e5dae120': 'Ape',
 'cfe78d65': 'Cappello e scopa',
 '2fc9c24e': 'Gufo con aureola',
 '06883a5b': 'Vecchie bottiglie',
 '0d511ec7': 'Volto di loto',
 'f86c21f2': 'Orso della luna',
 '5ff64a7c': 'Sole sorridente',
 '198420ca': 'Cornice rotonda',
 'a7426923': 'Spadaccino incappucciato',
 '14839fc9': 'Mandala stella',
 '81ca6074': "Ritratto d'aquila",
 'ae932cf6': 'Fantasma del bosco',
 '9b8ce79e': 'Polpo',
 '15582970': 'Nodo a catena',
 'ed40b9b2': 'Pugnale e stella',
 '3b43ab01': 'Gatto con le stelle',
 'd2b16b58': 'Sole girasole',
 '4eab0edc': 'Cornice decorata per un nome',
 '3a90b1c0': 'Unicorno alato',
 '69508c4b': 'Villaggio al chiaro di luna',
 'fe38832c': 'Drago arrotolato',
 'e9e58f37': 'Mandala luna e stelle',
 '511f123d': 'Farfalla tra i fiori',
 '94c23c63': 'Capanna nel bosco',
 '104cd291': 'Medaglione con tulipano',
 '2e0a30c6': 'Occhio di drago',
 'fea850e1': 'Viandante mascherato',
 '2fb5fd27': 'Albero della vita',
 '3b9b4b80': 'Gufo in volo',
 '003d8f90': 'Villaggio sotto le stelle',
 '9876608e': 'Stambecco in salto',
 '77befcd9': 'Grizzly sulla roccia del fiume',
 '2cb6b186': 'Gatto tigrato raggiante',
 '50c7c7c1': 'Albero al chiaro di luna',
 '82717b4a': "Ritratto d'orso",
 '1d2a057f': 'Farfalla con fiori',
 'd9f5a6ca': 'Farfalla tribale',
 '9b80fd97': 'Leone ruggente',
 '64d7d37c': 'Leone maestoso',
 'd02ed807': 'Aquila con fiori',
 '3152be88': 'Drago tribale',
 'aa9f493e': 'Falena luna',
 '1fcaeda8': 'Funghi',
 '6353674d': 'Colibrì e fiori a trombetta',
 '5ea5ccad': 'Farfalla semplice',
 'ac8b9bed': 'Tartaruga marina',
 'd82a41a6': 'Testa di cavallo',
 '3a373537': 'Coniglio tra i fiori',
 'b03a3998': 'Piccolo riccio',
 'c69e11d9': 'Rosa classica',
 '6386a97c': 'Girasole',
 '9892638d': 'Tulipano con raggi',
 '75314e80': 'Libellula',
 '4ac7b4d3': 'Alligatore americano',
 '3bbe6ac6': 'Armadillo su un sentiero sabbioso',
 '251d9123': 'Tasso',
 'a68e173c': 'Aquila calva su un ramo di pino',
 '8154fb04': 'Castoro allo stagno',
 '0513411d': 'Martin pescatore americano',
 '1f1de242': 'Beluga',
 'c053d54d': 'Pecora delle Montagne Rocciose',
 '0d36cca2': 'Ghiandaia azzurra e ghiande',
 'aa14942c': 'Lince rossa sul masso',
 'dcbb2b9a': 'Wapiti maschio',
 '614b3066': 'Alce nella palude',
 'fd4cfd40': 'Oca del Canada',
 '25568dde': 'Caribù nella tundra',
 '5003f2cd': 'Beccofrusone dei cedri',
 '7ea7f3f1': 'Tamia',
 'c1c2a373': 'Pecari dal collare',
 'e93239f6': 'Strolaga maggiore',
 '1e51cf02': 'Coyote sul crinale',
 'cbdbaf67': 'Cervo maschio dalla coda bianca',
 '46b881d5': 'Tartaruga scatola della Carolina',
 '4f65d503': 'Furetto dai piedi neri',
 '3404a3cd': 'Mostro di Gila',
 '2aabae1d': 'Aquila reale',
 '72bbf20c': 'Lupo grigio',
 '273d5201': 'Marmotta americana',
 '3e95b5f4': 'Foca comune',
 '7e748874': 'Poiana sulla sporgenza',
 '84443e10': 'Airone nella palude',
 '8d282059': 'Megattera',
 '9fdf3035': 'Germano reale',
 '22f9b2d6': 'Lamantino',
 '24b6a0c2': 'Visone',
 'f9026099': 'Capra delle nevi',
 '256da443': 'Puma a riposo',
 '28f7ef30': 'Bue muschiato',
 '13f4aff5': 'Opossum sul ramo',
 'd083078b': 'Orca che salta',
 '7e230886': 'Gufo della Virginia',
 'eedd3f12': 'Pellicano sul palo',
 '9201f78e': 'Falco pellegrino',
 '05137da9': 'Pika con fiori di campo',
 '06f39a46': 'Martora',
 '588e9338': 'Orso polare',
 'd468229c': 'Cane della prateria',
 '7c9961f6': 'Antilocapra',
 'b35292df': 'Pulcinella di mare',
 '689e5bd0': 'Serpente a sonagli',
 'f991b473': 'Volpe rossa',
 '29c624a9': 'Bassarisco',
 '2bd11948': 'Lontra di fiume',
 '91b4ac36': 'Corridore della strada',
 'c9c31de3': 'Pettirosso americano',
 'b25dda5b': 'Gru canadese',
 '94a694ce': 'Salamandra maculata',
 'd04ecf63': 'Moffetta striata',
 '60c7d771': 'Tricheco sul ghiaccio',
 '74ab364b': 'Tacchino selvatico',
 '2f53e6e0': 'Ghiottone',
 '92d03813': 'Picchio crestato'}

TIPS = {'27cbe356': "L'ala scura e la stria dell'occhio reggono tutto il disegno. Costruiscile in tre passate "
             'leggere invece di una sola passata calda, così i bordi delle piume restano netti.',
 '86828dcc': "Lancia il pelo della coda in lunghe curve dal centro della coda verso l'esterno. Tieni chiaro "
             'il bordo della coda perché sembri soffice.',
 'd10bf0aa': 'La neve è legno nudo. Ombreggia con un puntinato leggero solo le ombre sulla neve, sotto gli '
             'alberi e sotto il tetto della baita.',
 'f09e33b6': 'Tieni le ali chiare e pirografa solo le linee delle piume. Gola e dorso più scuri fanno '
             'sembrare le ali in movimento.',
 '0c14dec0': 'Pirografa prima le venature scure delle ali e lascia chiare le celle tra di esse. I puntini '
             'bianchi sul bordo delle ali restano legno nudo.',
 '8a4b42d0': 'Segna il centro con un puntino a matita e pirografa una sezione, poi gira la tavoletta e '
             'ripeti. Tutte le sezioni saranno uguali.',
 'a7c2c4e1': 'Guarda una foto del tuo cane. Aggiungere un piccolo dettaglio, come una medaglietta con il '
             'nome, lo trasforma in un regalo.',
 '2690b217': 'Pirografa prima le corna, finché la mano è fresca. Ombreggia solo un lato di ogni punta perché '
             'sembrino rotonde.',
 'b9c4ac84': 'Pirografa prima la farfalla, poi i raggi. Ferma i raggi poco prima delle ali così la farfalla '
             'resta ben leggibile.',
 '3f754877': 'Scurisci ogni placca del carapace verso i bordi e lascia il centro più chiaro. Questo solo '
             'trucco rende il guscio bombato.',
 'fef879c6': "Pirografa le vele molto leggermente con un'ombra morbida su un lato. Tieni i toni scuri per lo "
             'scafo e le onde sotto.',
 '05a79c53': 'Gli alberi lontani devono essere più chiari e meno dettagliati di quelli davanti. Così nasce '
             'la sensazione di profondità.',
 '80640ccf': 'Usa cerchietti stretti e corti su testa e gobba, e tratti più lunghi e chiari sulla metà '
             'posteriore. Il contrasto mette in risalto il mantello irsuto.',
 'ef999a47': "Usa lunghi tratti simili alla corteccia per la barba e un'ombra più scura nelle fessure "
             'profonde, perché il volto sembri scolpito.',
 '493958de': 'Pirografa i capelli con lunghi tratti a S. Ombreggia le squame della coda una fila alla volta, '
             'più scure sul bordo inferiore di ogni squama.',
 'a1036ca0': 'Lascia le piccole stelle in legno nudo e puntina lo sfondo intorno. Non pirografare le stelle.',
 '0a110fc7': "Questa lepre è quasi bianca, quindi tieni l'ombra leggera. Pirografa più scuri l'occhio, le "
             "punte delle orecchie e l'ombra sotto il corpo.",
 '45004706': "Tira ogni aculeo dal corpo verso l'esterno e solleva sulla punta. Sovrapponi gli aculei: più "
             'scuri alla base, più chiari verso le punte.',
 '5abb9349': 'Il pelo bianco delle guance e del petto resta quasi nudo. Scurisci solo la zona subito '
             'intorno, così risalta.',
 '6ba6ccf2': 'La maschera nera sul muso è il punto più scuro della pagina. Pirografala per ultima, dopo il '
             "resto dell'uccello, così puoi giudicare quanto deve essere scura.",
 '1b147579': 'Vai piano sulla mascherina intorno agli occhi. Lascia un sottile anello chiaro intorno a ogni '
             'occhio perché brilli nella maschera scura.',
 '5a15a3d6': "Pirografa la luna un po' più chiara del motivo solare intorno, così diventa il centro "
             "dell'attenzione.",
 'e96ccc9e': 'Pirografa la roccia con un tratteggio incrociato ruvido e il lupo con tratti tirati morbidi; '
             'il contrasto fa risaltare il lupo.',
 '4a0450b7': 'Ogni zona di colore diventa un tono diverso. Prima di iniziare pianifica 4 toni: strisce '
             'bianche, petto chiaro, dorso medio, testa scura.',
 'e5dae120': 'Usa cerchietti per il corpo peloso e linee molto sottili e chiare per le venature delle ali.',
 'cfe78d65': "Pirografa le setole della scopa con tratti lunghi e veloci dalla legatura verso l'esterno, più "
             'scuri vicino alla legatura.',
 '2fc9c24e': "Tieni l'aureola chiara e uniforme. Un anello di puntinato fine è più morbido di una linea "
             'scura continua.',
 '06883a5b': 'Il vetro è tutto riflessi: lascia su ogni bottiglia lunghe strisce chiare non pirografate e '
             'scurisci i bordi.',
 '0d511ec7': "Tieni il volto molto chiaro, con un'ombreggiatura solo morbida. Metti più dettagli e scuri nei "
             'petali intorno.',
 'f86c21f2': 'Pirografa la falce di luna sulla fronte molto leggermente, perché si legga come un segno e non '
             'come un buco.',
 '5ff64a7c': "Ombreggia i raggi dal viso verso l'esterno e tieni il viso più chiaro, così il sorriso resta "
             'ben leggibile.',
 '198420ca': 'Pirografa al centro una breve frase, una data di nozze o il nome di un animale. Centra il '
             'testo piegando a metà una copia su carta.',
 'a7426923': 'Pirografa le volute di fumo con pochissimo calore e tratti veloci, così sembrano morbide e in '
             'movimento.',
 '14839fc9': 'Usa la stessa impostazione di calore per ogni ripetizione. Scrivila nelle note per poterla '
             'ritrovare.',
 '81ca6074': 'Ogni piuma è più scura alla base, dove passa sotto la successiva. Lavora per file dal becco '
             'verso il petto.',
 'ae932cf6': 'La veste della figura è più scura al centro e sfuma tra gli alberi. Costruiscila lentamente '
             'con molti strati leggeri.',
 '9b8ce79e': 'Ombreggia sotto ogni tentacolo dove si arriccia, e lascia le ventose come cerchi chiari con un '
             'bordo scuro su un lato.',
 '15582970': "Ogni anello passa sopra e sotto il successivo. Scurisci l'anello che passa sotto proprio dove "
             'scompare.',
 'ed40b9b2': 'Lascia non pirografata una sottile linea chiara lungo la lama. Quel riflesso la fa sembrare di '
             'metallo.',
 '3b43ab01': 'Lascia in ogni occhio un minuscolo punto non pirografato come riflesso di luce. Dà vita al '
             'gatto.',
 'd2b16b58': 'Ombreggia ogni petalo più scuro alla base, dove tocca il viso, e più chiaro sulla punta.',
 '4eab0edc': "Il centro libero è fatto per un nome, una data o un'iniziale di famiglia. Scrivi prima le "
             'lettere a matita, poi pirografale con la punta da scrittura.',
 '3a90b1c0': 'Pirografa le piume delle ali per file, più scure dove ogni fila passa sotto quella sopra.',
 '69508c4b': 'Pirografa il cielo con un puntinato leggero e uniforme e lascia nude la luna e le stelle. '
             'Tieni i muri delle case più chiari dei tetti.',
 'fe38832c': 'Lavora le squame per file lungo il corpo. Ogni squama ha un bordo scuro sul lato opposto alla '
             'luce.',
 'e9e58f37': 'Pirografa prima tutti i contorni con la stessa impostazione di calore, poi ombreggia anello '
             "per anello dal centro verso l'esterno.",
 '511f123d': 'Tanti fiori sovrapposti: ombreggia dove un petalo passa sotto un altro. È questo che crea '
             'profondità.',
 '94c23c63': 'Lascia nude le finestre e puntina delicatamente intorno. La capanna sembrerà illuminata da una '
             'luce calda.',
 '104cd291': 'Pirografa prima il bordo rotondo, poi il tulipano. Girare la tavoletta mentre procedi mantiene '
             'il cerchio regolare.',
 '2e0a30c6': "Inizia dalla pupilla e dall'occhio, poi costruisci le squame verso l'esterno. Tieni sul bulbo "
             'un riflesso chiaro non pirografato.',
 'fea850e1': 'Pieghe del tessuto: pirografa scuro nella parte profonda di ogni piega e lascia chiara la '
             'parte in rilievo. Segui la piega con tratti lunghi.',
 '2fb5fd27': 'Rami e radici si rispecchiano. Pirografa un ramo, poi la radice corrispondente, così i due '
             'lati restano equilibrati.',
 '3b9b4b80': "Pirografa ogni lunga penna dell'ala con un solo tratto costante. Tratti corti e spezzati "
             'sembrano disordinati sulle piume grandi.',
 '003d8f90': 'Il cielo a vortici richiede pazienza: pirografa i vortici con lunghi tratti curvi, tutti nella '
             'stessa direzione.',
 '9876608e': 'Tieni chiare le stelle intorno allo stambecco. Un animale scuro su uno sfondo chiaro mostra '
             'meglio il movimento.',
 '77befcd9': 'Fai prima le grandi ombre con la punta per sfumare, poi aggiungi sopra i tratti del pelo con '
             'la punta da scrittura. Tieni il muso più chiaro del corpo.',
 '2cb6b186': 'Pirografa le strisce tigrate con tratti tirati nella direzione del pelo, mai come forme piene '
             'e piatte.',
 '50c7c7c1': 'Lascia la luna piena in legno nudo. Un anello morbido di puntinato intorno la fa brillare.',
 '82717b4a': "Il pelo dell'orso è folto: usa tratti tirati più lunghi e sovrapposti e costruisci le zone "
             'scure in tre o quattro strati leggeri.',
 '1d2a057f': 'Tieni i fiori più chiari della farfalla, così è chiaramente lei il soggetto principale.',
 'd9f5a6ca': "Forme decise come queste stanno meglio con un'ombreggiatura liscia e uniforme. Usa la punta "
             'per sfumare a basso calore e riempi lentamente a piccoli cerchi.',
 '9b80fd97': 'Ombreggia la bocca aperta a strati. Lascia i denti in legno nudo con un sottile contorno scuro '
             'per il contrasto più forte.',
 '64d7d37c': "La criniera è fatta di tanti riccioli. Pirografa ogni ricciolo più scuro all'interno della "
             'curva e lascialo sfumare verso la punta.',
 'd02ed807': "Ombreggia i fiori con delicatezza e tieni i toni più scuri per l'occhio e il bordo del becco "
             "dell'aquila.",
 '3152be88': 'Pirografa il contorno a velocità costante così lo spessore della linea non cambia mai. Poi '
             "riempi le forme con un'ombreggiatura liscia e piatta."}

STRINGS = {
    "Don't cut up your book":
        'Non tagliare il tuo libro',
    'Free printable patterns':
        'Modelli gratuiti da stampare',
    'Every pattern in this book is also available as a <b>printable PDF</b>. Print a pattern at any size, as many times as you like, and keep this book whole for reference.':
        'Ogni modello di questo libro è disponibile anche come <b>PDF da stampare</b>. Stampa un modello nella misura che vuoi, tutte le volte che vuoi, e tieni il libro intero come riferimento.',
    '<b>Bonus:</b> the download also includes {0} extra wildlife and practice designs that are not printed in this book.':
        '<b>Bonus:</b> il download include anche {0} disegni extra di animali selvatici e di esercizio che non sono stampati in questo libro.',
    'Scan the code with your phone camera to download it:':
        'Inquadra il codice con la fotocamera del telefono per scaricarlo:',
    'Printing tips':
        'Consigli per la stampa',
    'Print on plain paper at 100% ("actual size") for the size shown in the book. To fit a smaller or larger board, use the scale setting of your printer or a copy shop: 80% for a smaller piece, 120 to 150% for a bigger one. Measure your board first, then choose the size.':
        'Stampa su carta normale al 100% («dimensioni effettive») per ottenere la misura indicata nel libro. Per una tavoletta più piccola o più grande usa la scala della stampante o di una copisteria: 80% per un pezzo più piccolo, dal 120 al 150% per uno più grande. Misura prima la tavoletta, poi scegli la dimensione.',
    'You may also photocopy a pattern for your own use. The patterns are printed on one side only, so you can carefully cut along the inner margin if you prefer.':
        'Puoi anche fotocopiare un modello per uso personale. I modelli sono stampati su un solo lato, quindi se preferisci puoi ritagliarli con cura lungo il margine interno.',
    'Contents':
        'Indice',
    'How to use this book':
        'Come usare questo libro',
    'Part 1: Beginner guide':
        'Parte 1: Guida per principianti',
    'What you need':
        'Cosa ti serve',
    'Safety first':
        'Prima di tutto la sicurezza',
    'Choosing your wood':
        'Scegliere il legno',
    'Preparing the surface':
        'Preparare la superficie',
    'Transferring a pattern':
        'Trasferire un modello',
    'Heat, speed and pressure':
        'Calore, velocità e pressione',
    'Six techniques to master':
        'Sei tecniche da padroneggiare',
    'Building tone: light to dark':
        'Costruire i toni: dal chiaro allo scuro',
    'Your first burn, step by step':
        'La tua prima pirografia, passo dopo passo',
    'Fixing mistakes':
        'Correggere gli errori',
    'Finishing and sealing':
        'Finitura e protezione',
    'Part 2: Practice pages':
        'Parte 2: Pagine di esercizi',
    'Part 3: The patterns':
        'Parte 3: I modelli',
    'Patterns 1 to {0}, each with its Burn Guide':
        'Modelli da 1 a {0}, ognuno con la sua guida',
    'Index of all patterns':
        'Elenco di tutti i modelli',
    'This book is made for people who have never held a wood burning pen, and for those who want to get better. It has three parts:':
        'Questo libro è pensato per chi non ha mai preso in mano un pirografo e per chi vuole migliorare. È diviso in tre parti:',
    '<b>Part 1, the beginner guide</b>, explains tools, wood, safety, transferring and the six techniques you need. Read it once before you start; come back to it any time.':
        '<b>La parte 1, la guida per principianti</b>, spiega strumenti, legno, sicurezza, trasferimento e le sei tecniche che ti servono. Leggila una volta prima di iniziare e torna a consultarla quando vuoi.',
    '<b>Part 2, practice pages</b>, are drills you transfer to scrap wood to learn control and tone.':
        '<b>La parte 2, le pagine di esercizi</b>, contiene esercizi da trasferire su ritagli di legno per imparare il controllo e i toni.',
    '<b>Part 3, {0} patterns</b>, each marked Easy, Medium or Advanced with dots. Every pattern has its own <b>Burn Guide</b> on the facing page: time, wood size, which tips to use, step-by-step instructions, a pro tip, and space for your own notes and heat settings.':
        '<b>La parte 3, {0} modelli</b>, ognuno segnato con dei pallini come Facile, Intermedio o Avanzato. Ogni modello ha la sua <b>guida alla pirografia</b> nella pagina accanto: tempo, misura del legno, punte da usare, istruzioni passo dopo passo, un consiglio da esperto e spazio per le tue note e le impostazioni di calore.',
    '<b>Difficulty</b>':
        '<b>Difficoltà</b>',
    '<b>{0}</b>: {1}':
        '<b>{0}</b>: {1}',
    '<b>About the shading in the patterns</b>':
        '<b>Le ombreggiature nei modelli</b>',
    'The patterns are drawn the way they will be burned: dots (stippling), lines (hatching) and short strokes. You do not need to transfer every dot. Transfer the outlines and the main shadow edges, then keep the book open next to your board and copy the shading by eye.':
        'I modelli sono disegnati come verranno pirografati: punti (puntinato), linee (tratteggio) e brevi tratti. Non serve trasferire ogni punto. Trasferisci i contorni e i bordi principali delle ombre, poi tieni il libro aperto accanto alla tavoletta e copia le ombreggiature a occhio.',
    'Start here':
        'Inizia da qui',
    'Burn two or three Easy patterns before you try a Medium one, even if you have some experience. Every pen, tip and piece of wood behaves a little differently, and easy patterns teach you how yours behaves.':
        "Pirografa due o tre modelli facili prima di provarne uno intermedio, anche se hai già un po' di esperienza. Ogni pirografo, ogni punta e ogni pezzo di legno si comporta in modo un po' diverso, e i modelli facili ti insegnano come si comportano i tuoi.",
    'Part 1 · Beginner guide':
        'Parte 1 · Guida per principianti',
    '<b>The burner</b>':
        '<b>Il pirografo</b>',
    'Type':
        'Tipo',
    'What it is':
        "Che cos'è",
    'Good for':
        'Ideale per',
    'Solid-point pen':
        'Pirografo a punta fissa',
    'Looks like a soldering iron. Screw-in brass tips. Often one fixed heat or a simple dial.':
        'Sembra un saldatore. Punte in ottone a vite. Spesso un solo calore fisso o una manopola semplice.',
    'Low-cost start, bold lines, lettering, gourds.':
        'Iniziare spendendo poco, linee decise, scritte, zucche.',
    'Wire-nib burner':
        'Pirografo a filo',
    'A control box with a heat dial and light pens with thin wire tips. Heats and cools in seconds.':
        'Una centralina con regolazione del calore e penne leggere con sottili punte a filo. Si scalda e si raffredda in pochi secondi.',
    'Fine detail, shading, everything in this book. Recommended.':
        "Dettagli fini, ombreggiature, tutto ciò che c'è in questo libro. Consigliato.",
    '<b>The tips you will use most</b>':
        '<b>Le punte che userai di più</b>',
    'Tip':
        'Punta',
    'Shape':
        'Forma',
    'Use it for':
        'Per cosa usarla',
    'Writing / ball tip':
        'Punta da scrittura / a sfera',
    'A small round ball or loop':
        'Una piccola sfera rotonda o un anello',
    'Outlines, lettering, stippling, smooth curves in any direction.':
        'Contorni, scritte, puntinato, curve morbide in ogni direzione.',
    'Shading tip':
        'Punta per sfumare',
    'A flat spoon or paddle':
        'Un cucchiaio o una paletta piatta',
    'Soft, even tone over larger areas.':
        'Tono morbido e uniforme su aree più grandi.',
    'Skew / knife tip':
        'Punta a coltello / obliqua',
    'A thin angled blade':
        'Una lama sottile inclinata',
    'Crisp straight lines, fur and feather strokes, fine detail.':
        'Linee dritte e nette, tratti di pelo e piume, dettagli fini.',
    'Universal tip':
        'Punta universale',
    'A wedge (solid-point pens)':
        'Un cuneo (pirografi a punta fissa)',
    'Lines with the edge, shading with the flat side.':
        'Linee con lo spigolo, ombre con il lato piatto.',
    '<b>Other supplies</b>':
        '<b>Altro materiale</b>',
    'Wood: basswood rounds or boards (see page %d).':
        'Legno: rondelle o tavolette di tiglio (vedi pagina %d).',
    'Sandpaper in 220 and 320 or 400 grit, and a soft brush or cloth for dust.':
        'Carta abrasiva grana 220 e 320 o 400, e un pennello morbido o un panno per la polvere.',
    "Graphite transfer paper (not carbon paper), a pencil, painter's tape and a ballpoint pen.":
        'Carta da ricalco alla grafite (non carta carbone), una matita, nastro di carta e una penna a sfera.',
    'A kneaded or white eraser to remove pencil lines after burning.':
        'Una gomma pane o una gomma bianca per togliere i segni di matita dopo la pirografia.',
    'Needle-nose pliers to change hot tips, and a small fan or open window for ventilation.':
        'Pinze a becchi lunghi per cambiare le punte calde, e un piccolo ventilatore o una finestra aperta per aerare.',
    'Fine sandpaper (600 grit or finer) or a leather strop to keep tips clean.':
        'Carta abrasiva fine (grana 600 o più fine) o una striscia di cuoio per tenere pulite le punte.',
    'A wood burning tip reaches several hundred degrees. A few simple habits keep you safe:':
        'La punta di un pirografo raggiunge diverse centinaia di gradi. Poche semplici abitudini ti proteggono:',
    '<b>Always use the stand.</b> Put the pen in its stand every time you stop, even for a second.':
        '<b>Usa sempre il supporto.</b> Rimetti la penna sul supporto ogni volta che ti fermi, anche solo per un secondo.',
    '<b>Ventilate.</b> Work near an open window or let a small fan blow the smoke away from your face, not toward it. Take breaks.':
        "<b>Aera l'ambiente.</b> Lavora vicino a una finestra aperta o lascia che un piccolo ventilatore allontani il fumo dal viso, non verso di te. Fai delle pause.",
    '<b>Burn only natural wood.</b> Never burn painted, varnished, pressure-treated wood, MDF, particleboard or plastic. They give off harmful fumes.':
        '<b>Pirografa solo legno naturale.</b> Mai legno verniciato, laccato o trattato in autoclave, MDF, truciolato o plastica. Sprigionano fumi nocivi.',
    '<b>Change tips safely.</b> Turn the unit off and use pliers. Tips stay hot for a while.':
        "<b>Cambia le punte in sicurezza.</b> Spegni l'apparecchio e usa le pinze. Le punte restano calde per un po'.",
    '<b>Protect your table.</b> Work on a heat-resistant surface and keep paper and cloth away from the stand.':
        '<b>Proteggi il tavolo.</b> Lavora su una superficie resistente al calore e tieni carta e stoffa lontano dal supporto.',
    '<b>Unplug when done</b> and store the burner out of reach of children and pets.':
        '<b>Stacca la spina a fine lavoro</b> e riponi il pirografo lontano da bambini e animali.',
    '<b>Watch your hand.</b> Hold the pen by the grip, not near the tip. Some pens get warm with long use: rest and let it cool.':
        "<b>Attenzione alla mano.</b> Tieni la penna per l'impugnatura, non vicino alla punta. Alcune penne si scaldano con l'uso prolungato: fai una pausa e lasciala raffreddare.",
    'Comfort tip':
        'Consiglio di comodità',
    'Rest your hand on a folded paper towel while you work. It keeps sweat and skin oils off the wood, which can cause blotchy burning, and it protects your finished areas.':
        'Appoggia la mano su un foglio di carta da cucina piegato mentre lavori. Tiene lontani sudore e sebo dal legno, che possono rendere la pirografia macchiata, e protegge le parti già finite.',
    '<b>Before every session</b>':
        '<b>Prima di ogni sessione</b>',
    'Window open or fan on':
        'Finestra aperta o ventilatore acceso',
    'Stand in place, cord out of the way':
        "Supporto al suo posto, cavo non d'intralcio",
    'Pliers and a cleaned tip ready':
        'Pinze e punta pulita a portata di mano',
    'Scrap wood ready for a test burn':
        'Ritaglio di legno pronto per una prova',
    'Tea or water out of elbow reach':
        'Tè o acqua lontano dal gomito',
    'The right wood makes burning easy. Look for wood that is light in color, smooth, with fine and even grain.':
        'Il legno giusto rende facile la pirografia. Cerca un legno chiaro, liscio, con venatura fine e regolare.',
    'Wood':
        'Legno',
    'How it burns':
        'Come si pirografa',
    'Rating for beginners':
        'Voto per principianti',
    'Basswood (linden)':
        'Tiglio',
    'Soft, pale, very even grain. Burns smooth and predictable. Rounds with bark are easy to find.':
        'Tenero, chiaro, venatura molto regolare. Si pirografa in modo liscio e prevedibile. Le rondelle con corteccia si trovano facilmente.',
    '5 of 5: best choice':
        '5 su 5: la scelta migliore',
    'Birch plywood':
        'Compensato di betulla',
    'Pale and smooth, cheap, good for practice. The thin top layer can burn through if you press hard.':
        'Chiaro e liscio, economico, ottimo per esercitarsi. Lo strato superficiale sottile può bruciarsi se premi forte.',
    '4 of 5: great for practice':
        '4 su 5: ottimo per esercitarsi',
    'Poplar':
        'Pioppo',
    'Light and fairly even, but may have green or grey streaks.':
        'Chiaro e abbastanza regolare, ma può avere venature verdi o grigie.',
    '3 of 5: good':
        '3 su 5: buono',
    'Maple':
        'Acero',
    'Hard and very pale. Needs more heat and patience, gives crisp detail.':
        'Duro e molto chiaro. Richiede più calore e pazienza, dà dettagli nitidi.',
    '3 of 5: for later':
        '3 su 5: per più avanti',
    'Pine':
        'Pino',
    'Soft and hard rings side by side and sticky resin. Lines wander and smoke.':
        "Anelli teneri e duri uno accanto all'altro e resina appiccicosa. Le linee deviano e fa fumo.",
    '1 of 5: avoid at first':
        "1 su 5: da evitare all'inizio",
    'Oak, ash':
        'Quercia, frassino',
    'Open grain with deep pores. Fine lines skip.':
        'Venatura aperta con pori profondi. Le linee sottili saltano.',
    '<b>Other surfaces you can burn</b>':
        '<b>Altre superfici da pirografare</b>',
    'Cork coasters, natural leather (vegetable-tanned only), dried gourds, unfinished wooden spoons and cutting boards (burn on the back, not the cutting side), and thick watercolor paper.':
        'Sottobicchieri di sughero, cuoio naturale (solo conciato al vegetale), zucche essiccate, cucchiai e taglieri in legno grezzo (pirografa il retro, non il lato su cui tagli) e carta da acquerello spessa.',
    'Choosing a board':
        'Scegliere una tavoletta',
    "Hold the board flat to a window and look across it. Pick one without dark streaks, cracks or knots in the area where your design will go. Check the size you need on each pattern's Burn Guide.":
        'Tieni la tavoletta piatta contro una finestra e guardala di sbieco. Scegline una senza venature scure, crepe o nodi nella zona dove andrà il disegno. La misura necessaria è indicata nella guida di ogni modello.',
    '<b>Where to find wood</b>':
        '<b>Dove trovare il legno</b>',
    'Craft stores and online shops sell basswood rounds ("live edge" slices with bark) and smooth basswood boards in many sizes. Hardware stores sell birch plywood: ask for a cabinet grade with a smooth face. Buy a few extra small pieces for testing.':
        'I negozi di belle arti e hobbistica e i negozi online vendono rondelle di tiglio (fette con corteccia) e tavolette di tiglio lisce in molte misure. Nei negozi di bricolage trovi il compensato di betulla: chiedi una qualità da mobili con la faccia liscia. Compra qualche pezzetto in più per le prove.',
    'Smooth wood is the secret to clean lines. On rough wood the tip catches and skips.':
        'Il legno liscio è il segreto delle linee pulite. Sul legno ruvido la punta si impunta e salta.',
    '<b>Sand with the grain</b> using 220 grit on a sanding block. Use light, even strokes.':
        '<b>Carteggia seguendo la venatura</b> con grana 220 su un tampone. Usa passate leggere e regolari.',
    '<b>Finish with 320 or 400 grit</b> until the surface feels silky.':
        '<b>Rifinisci con grana 320 o 400</b> finché la superficie non è setosa al tatto.',
    '<b>Optional, for the smoothest surface:</b> wipe the board with a damp cloth, let it dry, and sand lightly again. This removes fibers that would stand up later.':
        '<b>Facoltativo, per la superficie più liscia:</b> passa un panno umido sulla tavoletta, lasciala asciugare e carteggia di nuovo leggermente. Così togli le fibre che si solleverebbero più tardi.',
    '<b>Remove all dust</b> with a soft brush or a dry cloth.':
        '<b>Togli tutta la polvere</b> con un pennello morbido o un panno asciutto.',
    '<b>Check under side light.</b> Hold a lamp low to the side. Scratches and bumps cast shadows: sand them out now.':
        '<b>Controlla con luce radente.</b> Tieni una lampada bassa di lato. Graffi e irregolarità fanno ombra: carteggiali adesso.',
    '<b>Test on the back.</b> Burn a few lines on the back or the edge to feel how this piece of wood reacts.':
        '<b>Prova sul retro.</b> Pirografa qualche linea sul retro o sul bordo per sentire come reagisce questo pezzo di legno.',
    'Plan the placement':
        'Pianifica la posizione',
    'Lay a paper copy of the pattern on the board before transferring. Move it around until it sits well, away from knots and cracks, and with room for a hanging hole or a name if you want one.':
        'Appoggia una copia su carta del modello sulla tavoletta prima di trasferirlo. Spostala finché non è ben posizionata, lontana da nodi e crepe, con spazio per un foro per appenderla o un nome, se vuoi.',
    '<b>Keep it clean</b>':
        '<b>Mantieni tutto pulito</b>',
    'Wash your hands before you start, and avoid hand cream. Graphite smudges can be lifted with a kneaded eraser before burning; once burned over, they stay. Store prepared boards flat in a dry place.':
        "Lavati le mani prima di iniziare ed evita la crema per le mani. Le macchie di grafite si tolgono con la gomma pane prima di pirografare; una volta bruciate, restano. Conserva le tavolette preparate in piano e all'asciutto.",
    'You only need to transfer <b>outlines and the main shadow edges</b>. Shading is added by eye.':
        'Basta trasferire <b>i contorni e i bordi principali delle ombre</b>. Le ombreggiature si aggiungono a occhio.',
    'tape: hinge on top':
        'nastro: cerniera in alto',
    'pattern (face up)':
        'modello (lato stampato su)',
    'graphite paper':
        'carta alla grafite',
    'wood (sanded)':
        'legno (carteggiato)',
    '<b>Method 1: graphite transfer paper</b> (easiest)':
        '<b>Metodo 1: carta da ricalco alla grafite</b> (il più facile)',
    'Tape the pattern to the board along the top edge only, so it works like a hinge.':
        'Fissa il modello alla tavoletta con il nastro solo lungo il bordo superiore, così funziona come una cerniera.',
    'Slide graphite paper, dark side down, under the pattern.':
        'Infila la carta alla grafite, lato scuro in giù, sotto il modello.',
    'Trace the lines with a ballpoint pen and light pressure. Lift a corner now and then to check.':
        'Ripassa le linee con una penna a sfera premendo leggermente. Ogni tanto solleva un angolo per controllare.',
    '<b>Method 2: pencil rub-on</b> (no special paper)':
        '<b>Metodo 2: matita sul retro</b> (senza carta speciale)',
    'Turn the printed pattern over and cover the back of the lines with a soft pencil (2B to 6B).':
        'Gira il modello stampato e copri il retro delle linee con una matita morbida (da 2B a 6B).',
    'Tape it face up on the board and trace the lines. The graphite on the back transfers to the wood.':
        'Fissalo con il lato stampato in su sulla tavoletta e ripassa le linee. La grafite sul retro passa sul legno.',
    '<b>Method 3: heat transfer</b> (for solid-point pens)':
        '<b>Metodo 3: trasferimento a caldo</b> (per pirografi a punta fissa)',
    'Print a <b>mirrored</b> copy on a laser printer (inkjet does not work). Tape it face down and rub it with a transfer tip at low heat; the toner melts onto the wood. Practice on scrap first.':
        "Stampa una copia <b>speculare</b> con una stampante laser (a getto d'inchiostro non funziona). Fissala con il lato stampato sul legno e strofinala con una punta da trasferimento a basso calore; il toner si scioglie sul legno. Fai prima una prova su un ritaglio.",
    'Avoid carbon paper':
        'Evita la carta carbone',
    'Office carbon paper leaves waxy ink that does not erase and can bleed into the wood when heated. Use graphite paper and erase leftover lines after burning.':
        'La carta carbone da ufficio lascia un inchiostro cerato che non si cancella e può penetrare nel legno con il calore. Usa la carta alla grafite e cancella le linee rimaste dopo la pirografia.',
    'Which method?':
        'Quale metodo?',
    'Best when':
        'Ideale quando',
    'Graphite paper':
        'Carta alla grafite',
    'You are starting out, or the wood is light in color. Fast and clean.':
        "Sei all'inizio, o il legno è chiaro. Veloce e pulito.",
    'Pencil rub-on':
        'Matita sul retro',
    'You have no transfer paper, or the pattern is small.':
        'Non hai carta da ricalco, o il modello è piccolo.',
    'Heat transfer':
        'Trasferimento a caldo',
    'You use a solid-point pen and want very precise lines.':
        'Usi un pirografo a punta fissa e vuoi linee molto precise.',
    'How dark a mark gets depends on three things. Learn to control them and you can burn anything:':
        'Quanto diventa scuro un segno dipende da tre cose. Impara a controllarle e potrai pirografare qualsiasi cosa:',
    '<b>Heat:</b> higher heat burns darker, but too much heat makes halos and rough lines.':
        '<b>Calore:</b> più calore dà un segno più scuro, ma troppo calore crea aloni e linee irregolari.',
    '<b>Speed:</b> moving slowly burns darker, moving quickly burns lighter. Speed is your main control.':
        '<b>Velocità:</b> muoversi piano scurisce, muoversi veloce schiarisce. La velocità è il tuo controllo principale.',
    '<b>Pressure:</b> press lightly, like writing with a soft pencil. Let the heat do the work. Pressing hard digs grooves and bends wire tips.':
        '<b>Pressione:</b> premi leggermente, come scrivendo con una matita morbida. Lascia lavorare il calore. Premere forte scava solchi e piega le punte a filo.',
    '<b>Starting settings</b> (wire-nib burner with a 1 to 10 dial)':
        '<b>Impostazioni di partenza</b> (pirografo a filo con manopola da 1 a 10)',
    'Goal':
        'Obiettivo',
    'Heat':
        'Calore',
    'Speed':
        'Velocità',
    'Very light tone':
        'Tono molto chiaro',
    '2 to 3':
        '2 - 3',
    'Fast':
        'Veloce',
    'Light to medium shading':
        'Ombra da chiara a media',
    '3 to 5':
        '3 - 5',
    'Medium':
        'Media',
    'Outlines':
        'Contorni',
    '4 to 6':
        '4 - 6',
    'Steady':
        'Costante',
    'Writing tip':
        'Punta da scrittura',
    'Dark accents':
        'Accenti scuri',
    '6 to 7':
        '6 - 7',
    'Slow':
        'Lenta',
    'Writing or shading tip':
        'Punta da scrittura o per sfumare',
    'Fine fur and feather strokes':
        'Tratti fini di pelo e piume',
    'Quick flicks':
        'Colpetti rapidi',
    'Skew tip':
        'Punta a coltello',
    "Every burner, tip and board is different, so these are only starting points. Test on scrap from the same board and write your best settings in the <b>Burn notes</b> on each pattern's guide page.":
        'Ogni pirografo, ogni punta e ogni tavoletta è diverso, quindi questi sono solo punti di partenza. Prova su un ritaglio della stessa tavoletta e scrivi le tue impostazioni migliori nelle <b>note di pirografia</b> nella guida di ogni modello.',
    'Layers beat heat':
        'Gli strati battono il calore',
    'For a dark area, make several light passes instead of one hot, slow pass. Layers give a smooth, rich tone. One hot pass gives a scorched, uneven patch that is hard to fix.':
        "Per un'area scura fai diverse passate leggere invece di una sola passata calda e lenta. Gli strati danno un tono liscio e pieno. Una passata troppo calda lascia una macchia bruciata e irregolare, difficile da correggere.",
    'Every pattern in this book is made from these six marks. The light-to-dark swatches show how each one builds tone.':
        'Ogni modello di questo libro è fatto con questi sei segni. I campioni dal chiaro allo scuro mostrano come ognuno costruisce i toni.',
    'Line work':
        'Il tratto',
    'Thin, medium and bold lines. Vary the weight: bold for outer edges, thin for details.':
        'Linee sottili, medie e decise. Varia lo spessore: deciso per i bordi esterni, sottile per i dettagli.',
    'Stippling':
        'Puntinato',
    'Dots made by touching and lifting the writing tip. More dots, closer together, make darker tones. Great for skies and soft shadows.':
        'Punti fatti appoggiando e sollevando la punta da scrittura. Più punti, più vicini, danno toni più scuri. Ottimo per cieli e ombre morbide.',
    'Hatching':
        'Tratteggio',
    'Parallel lines. Closer lines give darker tones. Follow the shape of the object.':
        "Linee parallele. Linee più vicine danno toni più scuri. Segui la forma dell'oggetto.",
    'Crosshatching':
        'Tratteggio incrociato',
    'A second layer of lines crossing the first. Used for the deepest shadows.':
        'Un secondo strato di linee che incrocia il primo. Per le ombre più profonde.',
    'Pull strokes':
        'Tratti tirati',
    'Short strokes that start dark and flick out light. Lift the pen while still moving. For fur, feathers, grass and hair.':
        'Tratti brevi che iniziano scuri e finiscono chiari. Solleva la penna mentre ti stai ancora muovendo. Per pelo, piume, erba e capelli.',
    'Scumbling':
        'Cerchietti',
    'Tiny overlapping circles. Gives a soft, rough texture for stone, bark, seeds and backgrounds.':
        'Minuscoli cerchi sovrapposti. Danno una texture morbida e ruvida per pietra, corteccia, semi e sfondi.',
    '<b>{0}</b>':
        '<b>{0}</b>',
    'A burn looks three-dimensional when it has a full range of tones: bare-wood highlights, soft middle tones and a few deep darks. A <b>value scale</b> is your map:':
        'Una pirografia sembra tridimensionale quando ha tutta la gamma dei toni: luci di legno nudo, mezzitoni morbidi e qualche scuro profondo. Una <b>scala dei toni</b> è la tua mappa:',
    'white':
        'bianco',
    'light':
        'chiaro',
    'medium':
        'medio',
    'dark':
        'scuro',
    'darkest':
        'scurissimo',
    '<b>Decide where the light comes from</b> before you start (usually the top left). Shadows fall on the opposite side.':
        "<b>Decidi da dove viene la luce</b> prima di iniziare (di solito dall'alto a sinistra). Le ombre cadono sul lato opposto.",
    '<b>Save the highlights.</b> Bare wood is your brightest white. Once it is burned, it cannot be made lighter, so leave highlights untouched from the start.':
        "<b>Risparmia le luci.</b> Il legno nudo è il tuo bianco più luminoso. Una volta bruciato non si può più schiarire, quindi lascia intatte le luci fin dall'inizio.",
    '<b>Build up slowly.</b> Shade the whole shadow area with one light layer, then add a second layer to the darker part, and a third only to the darkest part.':
        "<b>Costruisci piano.</b> Ombreggia tutta l'area d'ombra con uno strato leggero, poi aggiungi un secondo strato sulla parte più scura e un terzo solo sulla parte più scura di tutte.",
    '<b>Blend the edges.</b> Finish each shaded area with a lighter, faster pass where it meets a lighter area, so there are no hard steps.':
        "<b>Sfuma i bordi.</b> Completa ogni area ombreggiata con una passata più leggera e veloce dove incontra un'area più chiara, così non ci sono scalini netti.",
    '<b>Step back.</b> Look at your piece from two meters away every 20 minutes. Tone is easier to judge from a distance.':
        '<b>Fai un passo indietro.</b> Guarda il tuo lavoro da due metri di distanza ogni 20 minuti. I toni si giudicano meglio da lontano.',
    'Squint test':
        'La prova degli occhi socchiusi',
    'Half-close your eyes and compare your board to the pattern. Squinting hides the detail and shows only light and dark, so you will quickly see which areas need another layer.':
        'Socchiudi gli occhi e confronta la tavoletta con il modello. Socchiudendo gli occhi spariscono i dettagli e vedi solo chiari e scuri, così capisci subito quali zone hanno bisogno di un altro strato.',
    'We suggest the <b>Monarch on Milkweed</b> (pattern 5) as a first project. Plan about an hour.':
        "Come primo progetto ti consigliamo la <b>Monarca sull'asclepiade</b> (modello 5). Calcola circa un'ora.",
    '<b>Prepare.</b> Sand a small basswood round and remove the dust. Open a window.':
        '<b>Prepara.</b> Carteggia una piccola rondella di tiglio e togli la polvere. Apri una finestra.',
    '<b>Transfer</b> the outline with graphite paper. Erase any smudges with a kneaded eraser.':
        '<b>Trasferisci</b> il contorno con la carta alla grafite. Togli le macchie con la gomma pane.',
    '<b>Warm up.</b> Fit the writing tip, set the heat to about 4 and burn a few lines and dots on scrap or on the back.':
        '<b>Riscaldamento.</b> Monta la punta da scrittura, imposta il calore a circa 4 e pirografa qualche linea e qualche punto su un ritaglio o sul retro.',
    '<b>Hold the pen like a pencil</b>, a little further back than usual. Rest your hand on a paper towel.':
        "<b>Tieni la penna come una matita</b>, un po' più indietro del solito. Appoggia la mano su un foglio di carta da cucina.",
    '<b>Burn the outlines.</b> Start moving before the tip touches the wood and keep moving as you lift it, like a plane landing and taking off. This avoids dark dots at the start and end of each line.':
        "<b>Pirografa i contorni.</b> Inizia a muoverti prima che la punta tocchi il legno e continua a muoverti mentre la sollevi, come un aereo che atterra e decolla. Così eviti i punti scuri all'inizio e alla fine di ogni linea.",
    '<b>Turn the board, not your hand.</b> Always pull the pen toward you in a comfortable direction.':
        '<b>Gira la tavoletta, non la mano.</b> Tira sempre la penna verso di te in una direzione comoda.',
    '<b>Burn with the grain when you can.</b> Going across the grain the tip bumps over hard rings; slow down a little there.':
        "<b>Quando puoi, segui la venatura.</b> Attraverso la venatura la punta sobbalza sugli anelli duri; lì rallenta un po'.",
    '<b>Add shading</b> with the shading tip at low heat, close to the body, fading out toward the wing edges.':
        '<b>Aggiungi le ombre</b> con la punta per sfumare a basso calore, vicino al corpo, sfumando verso i bordi delle ali.',
    '<b>Clean the tip</b> every few minutes: let it cool a moment and wipe it on fine sandpaper or a leather strop. A dirty tip burns unevenly.':
        '<b>Pulisci la punta</b> ogni pochi minuti: lasciala raffreddare un attimo e passala su carta abrasiva fine o su una striscia di cuoio. Una punta sporca brucia in modo irregolare.',
    '<b>Let it cool, erase</b> the leftover pencil lines and admire your first burn!':
        '<b>Lascia raffreddare, cancella</b> i segni di matita rimasti e ammira la tua prima pirografia!',
    'Wrong: tip stopped on the wood, leaving dark blobs at both ends':
        'Sbagliato: la punta si è fermata sul legno e ha lasciato macchie scure alle estremità',
    'Right: moving while touching down and lifting, leaving clean tapered ends':
        'Giusto: appoggiare e sollevare in movimento, con estremità pulite e affusolate',
    'Everyone makes mistakes. Most of them can be fixed or hidden:':
        'Tutti sbagliano. La maggior parte degli errori si può correggere o nascondere:',
    'Problem':
        'Problema',
    'Why it happens':
        'Perché succede',
    'How to fix it':
        'Come correggerlo',
    'Dark dots at the start or end of lines':
        "Punti scuri all'inizio o alla fine delle linee",
    'The tip rested on the wood before moving or after stopping.':
        'La punta è rimasta ferma sul legno prima di partire o dopo essersi fermata.',
    'Touch down and lift off while moving. Practice on scrap.':
        'Appoggia e solleva la punta mentre ti muovi. Esercitati su un ritaglio.',
    'Line is too dark or wide':
        'Linea troppo scura o larga',
    'Heat too high or moving too slowly.':
        'Calore troppo alto o movimento troppo lento.',
    'Scrape lightly with a craft knife blade held flat, then sand with fine paper.':
        'Raschia leggermente con la lama di un taglierino tenuta piatta, poi carteggia con carta fine.',
    'Line is uneven or shaky':
        'Linea irregolare o tremolante',
    'Wrist too stiff, or going against a hard grain ring.':
        'Polso troppo rigido, o passaggio su un anello duro.',
    'Move from the elbow, turn the board, slow down across the grain.':
        'Muoviti dal gomito, gira la tavoletta, rallenta attraverso la venatura.',
    'Shading is blotchy':
        'Ombra macchiata',
    'Too much heat, dirty tip, or hand oils on the wood.':
        'Troppo calore, punta sporca o sebo della pelle sul legno.',
    'Lower the heat, clean the tip and add more light layers.':
        'Abbassa il calore, pulisci la punta e aggiungi altri strati leggeri.',
    'Halo of brown around a line':
        'Alone marrone intorno a una linea',
    'Heat too high for this wood.':
        'Calore troppo alto per questo legno.',
    'Turn the heat down. Light halos sand away.':
        'Abbassa il calore. Gli aloni leggeri si tolgono con la carta abrasiva.',
    'Pencil lines will not erase':
        'I segni di matita non si cancellano',
    'Graphite was pressed in or burned over.':
        'La grafite è stata premuta troppo o bruciata sopra.',
    'Use a kneaded eraser, then sand very lightly with 400 grit.':
        'Usa una gomma pane, poi carteggia molto leggermente con grana 400.',
    'Wire tip bends or stops heating':
        'La punta a filo si piega o non scalda più',
    'Pressing too hard, or the tip is loose.':
        'Pressione eccessiva, o punta allentata.',
    'Press lightly. Check the screw contacts and replace worn tips.':
        'Premi leggermente. Controlla le viti di contatto e sostituisci le punte consumate.',
    "When it can't be fixed":
        'Quando non si può correggere',
    'Change the design instead. A dark spot can become a shadow, a leaf, a knot in the wood or a few extra stars. Nobody but you knows what the pattern looked like.':
        "Cambia il disegno. Una macchia scura può diventare un'ombra, una foglia, un nodo del legno o qualche stella in più. Nessuno a parte te sa com'era il modello.",
    'A finish protects your work and makes the burned tones look richer.':
        'Una finitura protegge il lavoro e rende più ricchi i toni pirografati.',
    '<b>Erase</b> any transfer lines and sand the unburned areas very lightly with 400 grit. Brush off the dust.':
        '<b>Cancella</b> le linee di trasferimento e carteggia molto leggermente le parti non pirografate con grana 400. Spazzola via la polvere.',
    '<b>Optional color:</b> add watercolor, watercolor pencils or thinned acrylics now, before sealing.':
        '<b>Colore facoltativo:</b> aggiungi ora acquerelli, matite acquerellabili o acrilici diluiti, prima della protezione.',
    '<b>Seal</b> with one of the finishes below. Test on scrap first: some finishes darken the wood.':
        '<b>Proteggi</b> con una delle finiture qui sotto. Prova prima su un ritaglio: alcune finiture scuriscono il legno.',
    '<b>Add a hanger</b> on the back (a sawtooth hanger or a drilled hole with a ribbon) once it is dry.':
        '<b>Aggiungi un gancio</b> sul retro (un gancetto dentato o un foro con un nastro) quando è asciutto.',
    'Finish':
        'Finitura',
    'Look':
        'Aspetto',
    'Best for':
        'Ideale per',
    'Clear matte or satin spray':
        'Vernice spray trasparente opaca o satinata',
    'Natural, does not yellow much':
        'Naturale, ingiallisce poco',
    'Wall art, plaques, ornaments. Use thin coats.':
        'Quadri, targhe, decorazioni. In strati sottili.',
    'Danish oil or tung oil':
        'Olio danese o olio di tung',
    'Warm, deepens the wood color':
        'Caldo, scurisce il colore del legno',
    'Boards, boxes, rustic pieces.':
        'Taglieri, scatole, pezzi rustici.',
    'Beeswax or furniture wax':
        "Cera d'api o cera per mobili",
    'Soft, natural sheen':
        'Lucentezza morbida e naturale',
    'Spoons and items that are handled often.':
        'Cucchiai e oggetti maneggiati spesso.',
    'Spar urethane':
        'Vernice marina',
    'Glossy, very tough':
        'Lucida, molto resistente',
    'Outdoor signs.':
        'Insegne da esterno.',
    '<b>Gift ideas</b>':
        '<b>Idee regalo</b>',
    'House signs with a family name (see the frame patterns), coasters, recipe boards, keepsake boxes, Christmas ornaments on small rounds, pet memorial plaques, bookmarks on thin veneer, and personalized wedding or birth signs.':
        'Targhe per la porta con il cognome (vedi i modelli di cornice), sottobicchieri, taglieri per ricette, scatole dei ricordi, decorazioni natalizie su piccole rondelle, targhe in ricordo di un animale, segnalibri su impiallacciatura sottile e targhe personalizzate per matrimoni o nascite.',
    '<b>Caring for burned pieces</b>':
        '<b>Cura dei pezzi pirografati</b>',
    'Keep finished pieces out of strong direct sunlight: over the years, sun fades burned tones and yellows the wood. Dust with a soft dry cloth. Burned kitchen items should be hand-washed and oiled now and then, never put in the dishwasher.':
        'Tieni i pezzi finiti lontano dalla luce diretta del sole: con gli anni il sole sbiadisce i toni pirografati e ingiallisce il legno. Spolvera con un panno morbido e asciutto. Gli oggetti da cucina pirografati vanno lavati a mano e oliati ogni tanto, mai in lavastoviglie.',
    'Practice: line control':
        'Esercizio: controllo della linea',
    'Part 2 · Practice pages':
        'Parte 2 · Pagine di esercizi',
    'Transfer this page to a scrap board and burn over the grey lines. Try each row at three heat settings. Aim for even lines with clean ends.':
        'Trasferisci questa pagina su un ritaglio di legno e pirografa sopra le linee grigie. Prova ogni riga con tre impostazioni di calore. Punta a linee regolari con estremità pulite.',
    'Straight lines':
        'Linee dritte',
    'Long curves':
        'Curve lunghe',
    'Waves':
        'Onde',
    'Zigzag':
        'Zigzag',
    'Loops':
        'Riccioli',
    'Circles':
        'Cerchi',
    'Dots in a row':
        'Punti in fila',
    'Short flicks':
        'Colpetti brevi',
    'Spirals':
        'Spirali',
    'Practice: tones and textures':
        'Esercizio: toni e texture',
    'Transfer the boxes to scrap wood. Fill each value scale from white to darkest using only the technique named. Compare them: which one gives you the smoothest steps?':
        'Trasferisci i riquadri su un ritaglio di legno. Riempi ogni scala dei toni dal bianco al più scuro usando solo la tecnica indicata. Confrontale: quale ti dà i passaggi più uniformi?',
    'Shading tip (smooth)':
        'Punta per sfumare (liscia)',
    'TEXTURE SAMPLER':
        'CAMPIONARIO DI TEXTURE',
    'Fur (pull strokes)':
        'Pelo (tratti tirati)',
    'Feathers':
        'Piume',
    'Tree bark':
        'Corteccia',
    'Stone (scumbling)':
        'Pietra (cerchietti)',
    'Water':
        'Acqua',
    'Grass':
        'Erba',
    'PATTERN {0} OF {1}  ·  BURN GUIDE':
        'MODELLO {0} DI {1}  ·  GUIDA ALLA PIROGRAFIA',
    'TIME':
        'TEMPO',
    'BOARD SIZE':
        'MISURA DELLA TAVOLETTA',
    'TIPS':
        'PUNTE',
    'TECHNIQUES':
        'TECNICHE',
    'Step by step':
        'Passo dopo passo',
    'Pro tip for this pattern':
        'Consiglio da esperto per questo modello',
    'MY BURN NOTES':
        'LE MIE NOTE',
    'Date':
        'Data',
    'Board size':
        'Misura',
    'Tips used':
        'Punte usate',
    'Heat: light':
        'Calore: chiaro',
    'medium / dark':
        'medio / scuro',
    'Time spent':
        'Tempo impiegato',
    'Gift for':
        'Regalo per',
    'page {0}':
        'pagina {0}',
    'Thank you':
        'Grazie',
    'We hope this book helps you create pieces you are proud of, and gifts people will keep for years.':
        'Speriamo che questo libro ti aiuti a creare pezzi di cui andare fiero e regali che verranno conservati per anni.',
    'If it helped you, please consider leaving an honest review. Reviews help other beginners find the right book, and your feedback shapes the next edition.':
        'Se ti è stato utile, lascia una recensione sincera. Le recensioni aiutano altri principianti a trovare il libro giusto, e il tuo parere dà forma alla prossima edizione.',
    'Happy burning!':
        'Buona pirografia!',
    'Scan the code with your phone camera to download every pattern in this book, plus the bonus designs, as a printable PDF.':
        'Inquadra il codice con la fotocamera del telefono per scaricare tutti i modelli di questo libro, più i disegni bonus, in un PDF da stampare.',
    'Copyright © {0}{1}. All rights reserved.':
        'Copyright © {0}{1}. Tutti i diritti riservati.',
    'You may trace, transfer and burn the patterns in this book for personal projects and for gifts, and you may sell items you burned yourself by hand. You may not copy, share or sell the patterns themselves, in print or digital form.':
        'Puoi ricalcare, trasferire e pirografare i modelli di questo libro per progetti personali e regali, e puoi vendere gli oggetti che hai pirografato a mano tu stesso. Non puoi copiare, condividere o vendere i modelli in sé, né stampati né in formato digitale.',
    '<b>Safety notice.</b> Wood burning uses tools that get extremely hot and produces smoke. Always follow the instructions that came with your tool, work in a ventilated area and keep tools away from children. The author is not responsible for any injury or damage that results from the use of the information in this book.':
        "<b>Avvertenza di sicurezza.</b> La pirografia usa strumenti che diventano molto caldi e produce fumo. Segui sempre le istruzioni del tuo apparecchio, lavora in un ambiente aerato e tieni gli strumenti lontano dai bambini. L'autore non è responsabile di lesioni o danni derivanti dall'uso delle informazioni contenute in questo libro.",
    '<b>Bonus:</b> the download also includes extra designs that are not printed in this book.':
        '<b>Bonus:</b> il download include anche disegni extra che non sono stampati in questo libro.',
    'Notes':
        'Note',
    '{0}: printable patterns':
        '{0}: modelli da stampare',
    'Bonus':
        'Bonus',
    '{0}{1}. {2}  ·  {3}  ·  personal use only':
        '{0}{1}. {2}  ·  {3}  ·  solo per uso personale',
    'Digital version + {0} bonus designs':
        'Versione digitale + {0} disegni bonus',
    'Scan this code to get the digital version of every pattern in this book, plus {0} bonus designs.':
        'Inquadra questo codice per avere la versione digitale di tutti i modelli di questo libro, più {0} disegni bonus.',
    '<b>Scan here for the digital version and the {0} bonus designs:</b>':
        '<b>Inquadra qui per la versione digitale e i {0} disegni bonus:</b>',
    '<b>The QR code for the digital version and the bonus designs is on the last page of this book (page {0}).</b>':
        "<b>Il codice QR per la versione digitale e i disegni bonus si trova nell'ultima pagina di questo libro (pagina {0}).</b>",
}

# copyright page and two download codes
STRINGS.update({
    'Copyright and use':
        'Copyright e utilizzo',
    'You may trace, transfer and burn the patterns in this book for personal projects and for gifts, and you may sell items you burned yourself by hand. You may not copy, share, sell or give away the patterns or the digital files, in print or digital form.':
        'Puoi ricalcare, trasferire e pirografare i modelli di questo libro per progetti personali e per regali, e puoi vendere gli oggetti che hai pirografato tu stesso a mano. Non puoi copiare, condividere, vendere o regalare i modelli né i file digitali, né in forma stampata né in forma digitale.',
    'Every pattern in this book is also available as a <b>printable PDF</b>, plus {0} bonus designs that are not printed in this book. Print a pattern at any size, as many times as you like, and keep this book whole. <b>The download codes are on the last page of this book (page {1}).</b>':
        'Ogni modello di questo libro è disponibile anche come <b>PDF da stampare</b>, più {0} disegni bonus che non sono stampati in questo libro. Stampa un modello nella misura che vuoi, tutte le volte che vuoi, e tieni il libro intero. <b>I codici per il download sono nell’ultima pagina di questo libro (pagina {1}).</b>',
    'Scan a code with your phone camera to download every pattern in this book, plus {0} bonus designs. If the main download does not work, use the backup download.':
        'Inquadra un codice con la fotocamera del telefono per scaricare tutti i modelli di questo libro, più {0} disegni bonus. Se il download principale non funziona, usa il download di riserva.',
    'Main download':
        'Download principale',
    'Backup download':
        'Download di riserva',
})
