"""German edition of the book. Used by build_book.py --lang de.

STRINGS maps the English text in build_book.py to its translation; the other
tables translate the data in patterns.py."""

TITLE = 'Brandmalerei-Vorlagen'
SUBTITLE = '65 schattierte Pyrografie-Vorlagen mit Schritt-für-Schritt-Brennanleitung für jedes Motiv'
TAGLINE = 'Anfängerkurs · Übungsseiten · Leicht bis Fortgeschritten · Gratis-Bonusmotive zum Ausdrucken'

LEVELS = {'Easy': 'Leicht', 'Medium': 'Mittel', 'Advanced': 'Fortgeschritten'}

LEVEL_INFO = {'Easy': {'time': '1 bis 2 Stunden',
          'size': '15 bis 20 cm',
          'intro': 'Klare Umrisse und einfache Schattierung. Fang hier an, auch wenn du schon gebrannt hast: '
                   'Mit diesen Vorlagen lernst du am besten, wie sich dein Kolben verhält.'},
 'Medium': {'time': '2 bis 4 Stunden',
            'size': '20 bis 25 cm',
            'intro': 'Mehr Struktur und mehr Tonwerte. Du setzt Zugstriche, Schraffur und Punktieren '
                     'zusammen in einem Stück ein.'},
 'Advanced': {'time': '4 bis 8 Stunden oder mehr',
              'size': '25 bis 30 cm',
              'intro': 'Reiche Details und alle Tonwerte von Weiß bis Tiefbraun. Nimm dir Zeit und brenne in '
                       'mehreren Sitzungen.'}}

KINDS = {'fur': {'nibs': 'Schreibspitze (Kugel), Schattierspitze, kleine Messerspitze',
         'tech': 'Zugstriche, Schichten, weiche Schattierung',
         'steps': ['Übertrage den Umriss, die Augen, die Nase und ein paar Linien, die zeigen, in welche '
                   'Richtung das Fell wächst.',
                   'Brenne zuerst Augen und Nase mit der Schreibspitze bei mittlerer Hitze. Lass in jedem '
                   'Auge einen kleinen Punkt blankes Holz als Lichtreflex.',
                   'Brenne das Fell mit kurzen Zugstrichen in Wuchsrichtung. Beginne in den dunkelsten '
                   'Bereichen (um die Augen, unter dem Kinn, in den Ohren) und schwinge nach außen aus.',
                   'Mach Schatten dunkler, indem du mehr Strichlagen hinzufügst, nicht indem du die Hitze '
                   'erhöhst.',
                   'Zum Schluss ein heller Durchgang mit der Schattierspitze über die Schattenseite, um '
                   'alles zu verblenden.']},
 'feathers': {'nibs': 'Schreibspitze (Kugel), Messerspitze, Schattierspitze',
              'tech': 'Federreihen, feine Linien, Schichtschattierung',
              'steps': ['Übertrage den Umriss, das Auge, den Schnabel und die Kanten der wichtigsten '
                        'Federgruppen.',
                        'Brenne zuerst Auge und Schnabel. Lass im Auge einen Lichtreflex aus blankem Holz.',
                        'Arbeite Federreihe für Federreihe. Jede Feder ist an ihrem Ansatz am dunkelsten, wo '
                        'sie unter der nächsten Feder verschwindet.',
                        'Setz mit der Messerspitze feine Federäste, schräg von der Mitte jeder großen Feder '
                        'nach außen.',
                        'Vertiefe die Schatten dort, wo die Flügel auf den Körper treffen, und unter dem '
                        'Kopf mit ein paar zusätzlichen Schichten.']},
 'wings': {'nibs': 'Schreibspitze (Kugel), Schattierspitze',
           'tech': 'Umrisse, feine Adern, Punktieren',
           'steps': ['Übertrage den Körper, die Flügelränder und die wichtigsten Adern.',
                     'Brenne die Umrisse mit einer gleichmäßigen mittleren Linie. Brenne die Adern dünner '
                     'und heller.',
                     'Brenne dieselbe Stelle auf beiden Flügeln direkt nacheinander (Brett drehen), damit '
                     'beide Seiten gleich aussehen.',
                     'Fülle die Flügelmuster mit Punkten oder weicher Schattierung. Lass große Flächen für '
                     'den Kontrast blank.',
                     'Brenne den Körper zuletzt, mit kleinen Kreisen oder kurzen Strichen für eine '
                     'flauschige Struktur.']},
 'flower': {'nibs': 'Schreibspitze (Kugel), Schattierspitze',
            'tech': 'Blütenblatt-Schattierung, Verläufe, Linienarbeit',
            'steps': ['Übertrage die Umrisse der Blütenblätter, der Blätter und des Stiels.',
                      'Brenne alle Umrisse mit einer hellen, gleichmäßigen Linie.',
                      'Schattiere jedes Blütenblatt an seinem Ansatz und dort, wo es unter einem anderen '
                      'liegt, am dunkelsten und lass es zum Rand hin auslaufen.',
                      'Lass an eingerollten Blatträndern einen schmalen blanken Saum. So wirken sie, als '
                      'fiele Licht darauf.',
                      'Setz die Blattadern zuletzt mit schnellen, hellen Strichen von der Mittellinie nach '
                      'außen.']},
 'mandala': {'nibs': 'Schreibspitze (Kugel), Schattierspitze',
             'tech': 'Gleichmäßige Linien, Punktieren, wiederholte Schattierung',
             'steps': ['Übertrage sorgfältig. Markiere den Mittelpunkt und prüfe, ob die Kreise rund sind.',
                       'Brenne zuerst alle Umrisse mit einer Hitzeeinstellung, damit jede Linie gleich stark '
                       'ist.',
                       'Arbeite von der Mitte nach außen und dreh das Brett für jeden Abschnitt. Halte deine '
                       'Hand in derselben bequemen Position.',
                       'Schattiere die Wiederholungen Ring für Ring, damit jede Wiederholung in einem Ring '
                       'gleich aussieht.',
                       'Nimm Punktieren für Hintergrundflächen und spar die dunkelsten Töne nur für die '
                       'tiefsten Lücken auf.']},
 'scales': {'nibs': 'Schreibspitze (Kugel), Schattierspitze',
            'tech': 'Schuppenschattierung, Umrisse, Verläufe',
            'steps': ['Übertrage den Umriss und die wichtigsten Reihen von Schuppen oder Platten.',
                      'Brenne die Umrisse mit einer mittleren Linie.',
                      'Schattiere jede Schuppe oder Platte an einem Rand dunkler und in der Mitte heller. '
                      'Nimm jedes Mal dieselbe Seite.',
                      'Arbeite in Reihen am Körper entlang, damit das Licht immer aus derselben Richtung '
                      'kommt.',
                      'Dunkle die Bereiche ab, wo sich der Körper wegdreht oder unter etwas verschwindet.']},
 'scene': {'nibs': 'Schreibspitze (Kugel), Schattierspitze, Messerspitze',
           'tech': 'Tiefe, Punktieren, Schraffur, Rindenstruktur',
           'steps': ['Übertrage die Hauptformen: Gebäude, Bäume, den Horizont und den Weg oder das Wasser.',
                     'Brenne zuerst, was dir am nächsten ist, mit den kräftigsten Linien und den meisten '
                     'Details.',
                     'Brenne Dinge in der Ferne heller und mit weniger Details. Das gibt einer Szene Tiefe.',
                     'Brenne den Himmel mit leichtem Punktieren und lass Mond, Sterne und beleuchtete '
                     'Fenster als blankes Holz stehen.',
                     'Nimm senkrechte Zugstriche für Baumrinde und waagerechte Linien mit kleinen Lücken für '
                     'Wasser.']},
 'figure': {'nibs': 'Schreibspitze (Kugel), Schattierspitze',
            'tech': 'Stofffalten, weiche Schattierung, Schraffur',
            'steps': ['Übertrage den Umriss der Figur, das Gesicht und die wichtigsten Falten.',
                      'Brenne das Gesicht sehr hell. Ein Gesicht wirkt mit wenigen Linien und weicher '
                      'Schattierung am besten.',
                      'Brenne die Falten mit langen Strichen, die dem Stoff folgen: dunkel im tiefen Teil '
                      'jeder Falte, hell auf dem erhabenen Teil.',
                      'Bau die dunkelsten Bereiche langsam mit mehreren hellen Schichten auf.',
                      'Gestalte den Hintergrund zuletzt und halte ihn heller als die Figur.']},
 'object': {'nibs': 'Schreibspitze (Kugel), Schattierspitze, Messerspitze',
            'tech': 'Lichter, Kreuzschraffur, Struktur',
            'steps': ['Übertrage die Umrisse und markiere die Lichter mit einem leichten Bleistift-X (sie '
                      'bleiben blank).',
                      'Brenne die Umrisse mit einer mittleren Linie.',
                      'Schattiere jedes Objekt von seiner dunkelsten Seite zum Licht hin.',
                      'Nimm Kreuzschraffur für die tiefsten Schatten und lass die Lichter als blankes Holz '
                      'stehen.',
                      'Füge kleine Strukturdetails (Maserung, Borsten, Risse) zuletzt hinzu.']},
 'nature': {'nibs': 'Schreibspitze (Kugel), Schattierspitze',
            'tech': 'Strukturstriche, Punktieren, Schattierung',
            'steps': ['Übertrage die Hauptformen.',
                      'Brenne die Umrisse mit einer hellen, gleichmäßigen Linie.',
                      'Schattiere die Unterseiten und die vom Licht abgewandten Bereiche.',
                      'Füge Struktur hinzu: Rindenlinien, Moospunkte und Grasschwünge.',
                      'Prüfe das Gleichgewicht aus der Entfernung und dunkle nur dort ab, wo mehr Tiefe '
                      'nötig ist.']},
 'frame': {'nibs': 'Schreibspitze (Kugel), Schattierspitze, Kalligrafiespitze (optional)',
           'tech': 'Ornamentlinien, Punktieren, Schrift',
           'steps': ['Übertrage den Rahmen. Schreib deinen Namen, ein Datum oder ein Zitat mit Bleistift in '
                     'die Mitte und prüfe die Abstände.',
                     'Brenne zuerst die Rahmenumrisse und dreh dabei das Brett.',
                     'Schattiere den Rahmen: dunkler, wo sich Schnörkel nach unten einrollen, hell auf den '
                     'erhabenen Teilen.',
                     'Brenne die Schrift zuletzt mit der Schreibspitze bei mittlerer Hitze, langsam und '
                     'gleichmäßig.',
                     'Radiere die Bleistiftlinien weg, sobald das Holz abgekühlt ist.']}}

TITLES = {'27cbe356': 'Fischadler auf Treibholz',
 '86828dcc': 'Eichhörnchen mit Eichel',
 'd10bf0aa': 'Verschneite Hütte',
 'f09e33b6': 'Kolibri und Prunkwinde',
 '0c14dec0': 'Monarchfalter auf Seidenpflanze',
 '8a4b42d0': 'Lotus-Knoten-Mandala',
 'a7c2c4e1': 'Treuer Hund',
 '2690b217': 'Weißwedelhirsch',
 'b9c4ac84': 'Schmetterling im Sonnenkranz',
 '3f754877': 'Grüne Meeresschildkröte',
 'fef879c6': 'Großsegler',
 '05a79c53': 'Waldweg',
 '80640ccf': 'Amerikanischer Bison',
 'ef999a47': 'Baumgeist',
 '493958de': 'Meerjungfrau',
 'a1036ca0': 'Libelle mit Sternen',
 '0a110fc7': 'Schneeschuhhase',
 '45004706': 'Baumstachler auf dem Stamm',
 '5abb9349': 'Fuchsgesicht',
 '6ba6ccf2': 'Kardinal auf Hartriegel',
 '1b147579': 'Waschbär auf dem Baumstumpf',
 '5a15a3d6': 'Sonne-und-Mond-Mandala',
 'e96ccc9e': 'Wolf auf dem Felsen',
 '4a0450b7': 'Brautente auf dem Teich',
 'e5dae120': 'Honigbiene',
 'cfe78d65': 'Hut und Besen',
 '2fc9c24e': 'Eule mit Heiligenschein',
 '06883a5b': 'Alte Flaschen',
 '0d511ec7': 'Lotusgesicht',
 'f86c21f2': 'Mondbär',
 '5ff64a7c': 'Lächelnde Sonne',
 '198420ca': 'Runder Rahmen',
 'a7426923': 'Schwertkämpfer mit Kapuze',
 '14839fc9': 'Sternen-Mandala',
 '81ca6074': 'Adlerporträt',
 'ae932cf6': 'Waldphantom',
 '9b8ce79e': 'Oktopus',
 '15582970': 'Kettenknoten',
 'ed40b9b2': 'Dolch und Stern',
 '3b43ab01': 'Katze mit Sternen',
 'd2b16b58': 'Sonnenblumen-Sonnengesicht',
 '4eab0edc': 'Verzierter Namensrahmen',
 '3a90b1c0': 'Geflügeltes Einhorn',
 '69508c4b': 'Dorf im Mondschein',
 'fe38832c': 'Zusammengerollter Drache',
 'e9e58f37': 'Mond-und-Sterne-Mandala',
 '511f123d': 'Schmetterling in voller Blüte',
 '94c23c63': 'Hütte im Wald',
 '104cd291': 'Tulpenmedaillon',
 '2e0a30c6': 'Drachenauge',
 'fea850e1': 'Maskierter Wanderer',
 '2fb5fd27': 'Lebensbaum',
 '3b9b4b80': 'Eule im Flug',
 '003d8f90': 'Dorf unter den Sternen',
 '9876608e': 'Springender Steinbock',
 '77befcd9': 'Grizzly auf dem Flussfelsen',
 '2cb6b186': 'Getigerte Katze mit Sonnenkranz',
 '50c7c7c1': 'Baum im Mondschein',
 '82717b4a': 'Bärenporträt',
 '1d2a057f': 'Schmetterling mit Blüten',
 'd9f5a6ca': 'Tribal-Schmetterling',
 '9b80fd97': 'Brüllender Löwe',
 '64d7d37c': 'Majestätischer Löwe',
 'd02ed807': 'Adler mit Blumen',
 '3152be88': 'Tribal-Drache',
 'aa9f493e': 'Mondspinner',
 '1fcaeda8': 'Fliegenpilze',
 '6353674d': 'Kolibri und Trompetenblumen',
 '5ea5ccad': 'Einfacher Schmetterling',
 'ac8b9bed': 'Meeresschildkröte',
 'd82a41a6': 'Pferdekopf',
 '3a373537': 'Hase in Wildblumen',
 'b03a3998': 'Kleiner Igel',
 'c69e11d9': 'Klassische Rose',
 '6386a97c': 'Sonnenblume',
 '9892638d': 'Tulpe mit Sonnenstrahlen',
 '75314e80': 'Libelle',
 '4ac7b4d3': 'Mississippi-Alligator',
 '3bbe6ac6': 'Gürteltier auf sandigem Pfad',
 '251d9123': 'Dachs',
 'a68e173c': 'Weißkopfseeadler auf Kiefernast',
 '8154fb04': 'Biber am Teich',
 '0513411d': 'Gürtelfischer',
 '1f1de242': 'Belugawal',
 'c053d54d': 'Dickhornschaf',
 '0d36cca2': 'Blauhäher mit Eicheln',
 'aa14942c': 'Rotluchs auf dem Felsbrocken',
 'dcbb2b9a': 'Wapiti-Hirsch',
 '614b3066': 'Elchbulle im Sumpf',
 'fd4cfd40': 'Kanadagans',
 '25568dde': 'Karibu in der Tundra',
 '5003f2cd': 'Zedernseidenschwanz',
 '7ea7f3f1': 'Streifenhörnchen',
 'c1c2a373': 'Halsbandpekari',
 'e93239f6': 'Eistaucher',
 '1e51cf02': 'Kojote auf dem Grat',
 'cbdbaf67': 'Weißwedelhirsch-Bock',
 '46b881d5': 'Carolina-Dosenschildkröte',
 '4f65d503': 'Schwarzfußiltis',
 '3404a3cd': 'Gila-Krustenechse',
 '2aabae1d': 'Steinadler',
 '72bbf20c': 'Grauwolf',
 '273d5201': 'Waldmurmeltier',
 '3e95b5f4': 'Seehund',
 '7e748874': 'Bussard auf dem Felsvorsprung',
 '84443e10': 'Reiher im Sumpf',
 '8d282059': 'Buckelwal',
 '9fdf3035': 'Stockente',
 '22f9b2d6': 'Seekuh',
 '24b6a0c2': 'Mink',
 'f9026099': 'Schneeziege',
 '256da443': 'Puma in Ruhe',
 '28f7ef30': 'Moschusochse',
 '13f4aff5': 'Opossum auf dem Ast',
 'd083078b': 'Springender Orca',
 '7e230886': 'Virginia-Uhu',
 'eedd3f12': 'Pelikan auf dem Pfahl',
 '9201f78e': 'Wanderfalke',
 '05137da9': 'Pfeifhase mit Wildblumen',
 '06f39a46': 'Baummarder',
 '588e9338': 'Eisbär',
 'd468229c': 'Präriehund',
 '7c9961f6': 'Gabelbock',
 'b35292df': 'Papageitaucher',
 '689e5bd0': 'Klapperschlange',
 'f991b473': 'Rotfuchs',
 '29c624a9': 'Katzenfrett',
 '2bd11948': 'Fischotter',
 '91b4ac36': 'Rennkuckuck',
 'c9c31de3': 'Wanderdrossel',
 'b25dda5b': 'Kanadakranich',
 '94a694ce': 'Gefleckter Querzahnmolch',
 'd04ecf63': 'Streifenskunk',
 '60c7d771': 'Walross auf dem Eis',
 '74ab364b': 'Wildtruthahn',
 '2f53e6e0': 'Vielfraß',
 '92d03813': 'Helmspecht'}

TIPS = {'27cbe356': 'Der dunkle Flügel und der Augenstreif tragen dieses Motiv. Bau sie in drei hellen Durchgängen '
             'statt einem heißen auf, damit die Federkanten scharf bleiben.',
 '86828dcc': 'Schwing das Schwanzfell in langen Bögen von der Mittellinie des Schwanzes nach außen. Halte '
             'den Schwanzrand hell, damit er flauschig wirkt.',
 'd10bf0aa': 'Schnee ist blankes Holz. Schattiere mit leichtem Punktieren nur die Schatten auf dem Schnee, '
             'unter den Bäumen und unter dem Hüttendach.',
 'f09e33b6': 'Halte die Flügel hell und brenne nur die Federlinien. Kehle und Rücken dunkler, dann wirken '
             'die Flügel, als wären sie in Bewegung.',
 '0c14dec0': 'Brenne zuerst die dunklen Flügeladern und lass die Felder dazwischen hell. Die weißen Punkte '
             'am Flügelrand bleiben blankes Holz.',
 '8a4b42d0': 'Markiere die Mitte mit einem Bleistiftpunkt und brenne einen Abschnitt, dann dreh das Brett '
             'und wiederhole. So passen alle Abschnitte zusammen.',
 'a7c2c4e1': 'Schau dir ein Foto deines eigenen Hundes an. Ein kleines Detail, etwa eine Hundemarke mit '
             'Namen, macht daraus ein Geschenk.',
 '2690b217': 'Brenne zuerst das Geweih, solange deine Hand noch frisch ist. Schattiere nur eine Seite jeder '
             'Sprosse, damit sie rund wirkt.',
 'b9c4ac84': 'Brenne zuerst den Schmetterling, dann die Strahlen. Lass die Strahlen kurz vor den Flügeln '
             'enden, damit der Schmetterling klar bleibt.',
 '3f754877': 'Dunkle jede Panzerplatte zu ihren Rändern hin ab und lass die Mitte heller. Allein dieser '
             'Trick lässt den Panzer gewölbt aussehen.',
 'fef879c6': 'Brenne die Segel sehr hell mit weicher Schattierung auf einer Seite. Spar die dunklen Töne für '
             'den Rumpf und die Wellen darunter auf.',
 '05a79c53': 'Bäume in der Ferne sollten heller und weniger detailliert sein als die vorderen. So entsteht '
             'Tiefe.',
 '80640ccf': 'Nimm kurze, enge Kringel an Kopf und Buckel und längere, hellere Striche auf der hinteren '
             'Hälfte. Der Kontrast zeigt das zottelige Fell.',
 'ef999a47': 'Nimm lange, rindenartige Striche für den Bart und dunklere Schattierung in den tiefen Rissen, '
             'damit das Gesicht geschnitzt aussieht.',
 '493958de': 'Brenne die Haare in langen S-förmigen Strichen. Schattiere die Schwanzschuppen Reihe für '
             'Reihe, jeweils am unteren Schuppenrand dunkler.',
 'a1036ca0': 'Lass die kleinen Sterne als blankes Holz stehen und punktiere den Hintergrund um sie herum. '
             'Brenne die Sterne nicht.',
 '0a110fc7': 'Dieser Hase ist fast weiß, halte die Schattierung also hell. Brenne Auge, Ohrspitzen und den '
             'Schatten unter dem Körper am dunkelsten.',
 '45004706': 'Zieh jeden Stachel vom Körper nach außen und heb an der Spitze ab. Schichte die Stacheln: '
             'dunkler am Ansatz, heller zu den Spitzen.',
 '5abb9349': 'Das weiße Wangenfell und die Brust bleiben fast blank. Dunkle nur die Fläche direkt drumherum '
             'ab, dann leuchten sie.',
 '6ba6ccf2': 'Die schwarze Gesichtsmaske ist die dunkelste Stelle der Seite. Brenne sie zuletzt, nach dem '
             'Rest des Vogels, dann kannst du beurteilen, wie dunkel sie werden muss.',
 '1b147579': 'Geh bei der Maske um die Augen langsam vor. Lass um jedes Auge einen schmalen hellen Ring, '
             'damit es aus der dunklen Maske leuchtet.',
 '5a15a3d6': 'Brenne den Mond etwas heller als das Sonnenmuster um ihn herum, dann steht der Mond im '
             'Mittelpunkt.',
 'e96ccc9e': 'Brenne den Felsen mit rauer Kreuzschraffur und den Wolf mit weichen Zugstrichen; der Kontrast '
             'hebt den Wolf hervor.',
 '4a0450b7': 'Jedes Farbfeld wird zu einem anderen Ton. Plane vor dem Start 4 Töne: weiße Streifen, helle '
             'Brust, mittlerer Rücken, dunkler Kopf.',
 'e5dae120': 'Nimm kleine Kreise (Kringeln) für den flauschigen Körper und sehr dünne, helle Linien für die '
             'Flügeladern.',
 'cfe78d65': 'Brenne die Besenborsten als lange, schnelle Striche von der Bindung nach außen, am dunkelsten '
             'nah an der Bindung.',
 '2fc9c24e': 'Halte den Heiligenschein hell und gleichmäßig. Ein Ring aus feinen Punkten wirkt weicher als '
             'eine dunkle, durchgezogene Linie.',
 '06883a5b': 'Bei Glas geht es um Lichter: Lass auf jeder Flasche lange helle Streifen ungebrannt und dunkle '
             'die Ränder ab.',
 '0d511ec7': 'Halte das Gesicht sehr hell mit nur weicher Schattierung. Leg mehr Details und Dunkelheit in '
             'die Blütenblätter drumherum.',
 'f86c21f2': 'Brenne den Halbmond auf der Stirn sehr hell, damit er als Zeichnung wirkt, nicht als Loch.',
 '5ff64a7c': 'Schattiere die Strahlen vom Gesicht nach außen und halte das Gesicht selbst heller, damit das '
             'Lächeln gut erkennbar bleibt.',
 '198420ca': 'Brenne ein kurzes Zitat, ein Hochzeitsdatum oder den Namen eines Haustiers in die Mitte. '
             'Zentriere den Text, indem du eine Papierkopie in der Mitte faltest.',
 'a7426923': 'Brenne die Rauchschwaden mit sehr wenig Hitze und schnellen Strichen, damit sie weich und '
             'bewegt aussehen.',
 '14839fc9': 'Nimm für jede Wiederholung dieselbe Hitzeeinstellung. Schreib sie in deine Notizen, damit du '
             'später darauf zurückgreifen kannst.',
 '81ca6074': 'Jede Feder ist an ihrem Ansatz am dunkelsten, wo sie unter der nächsten verschwindet. Arbeite '
             'in Reihen vom Schnabel zur Brust.',
 'ae932cf6': 'Das Gewand der Figur ist in der Mitte am dunkelsten und verschwimmt mit den Bäumen. Bau es '
             'langsam mit vielen hellen Schichten auf.',
 '9b8ce79e': 'Schattiere unter jedem Tentakel, wo er sich einrollt, und lass die Saugnäpfe als helle Kreise '
             'mit einer dunklen Kante auf einer Seite.',
 '15582970': 'Jedes Glied läuft über und unter dem nächsten. Dunkle das untere Glied genau dort ab, wo es '
             'verschwindet.',
 'ed40b9b2': 'Lass einen schmalen hellen Streifen entlang der Klinge ungebrannt. Dieser Glanz lässt sie wie '
             'Metall aussehen.',
 '3b43ab01': 'Lass in jedem Auge einen winzigen ungebrannten Punkt als Lichtreflex. Er erweckt die Katze zum '
             'Leben.',
 'd2b16b58': 'Schattiere jedes Blütenblatt an seinem Ansatz, wo es auf das Gesicht trifft, dunkler und an '
             'der Spitze heller.',
 '4eab0edc': 'Die freie Mitte ist für einen Namen, ein Datum oder eine Familieninitiale gedacht. Schreib die '
             'Buchstaben erst mit Bleistift vor und brenne sie dann mit der Schreibspitze.',
 '3a90b1c0': 'Brenne die Federn der Flügel in Reihen, am dunkelsten dort, wo jede Reihe unter die '
             'darüberliegende greift.',
 '69508c4b': 'Brenne den Himmel mit hellem, gleichmäßigem Punktieren und lass Mond und Sterne blank. Halte '
             'die Hauswände heller als die Dächer.',
 'fe38832c': 'Arbeite die Schuppen in Reihen am Körper entlang. Jede Schuppe bekommt eine dunkle Kante auf '
             'der vom Licht abgewandten Seite.',
 'e9e58f37': 'Brenne zuerst alle Umrisse mit einer Hitzeeinstellung, dann schattiere Ring für Ring von der '
             'Mitte nach außen.',
 '511f123d': 'Viele überlappende Blüten: Schattiere dort, wo ein Blütenblatt unter einem anderen liegt. '
             'Genau das erzeugt Tiefe.',
 '94c23c63': 'Lass die Fenster blank und punktiere weich um sie herum. Dann sieht es aus, als brenne in der '
             'Hütte warmes Licht.',
 '104cd291': 'Brenne zuerst den runden Rand, dann die Tulpe. Wenn du das Brett dabei drehst, bleibt der '
             'Kreis gleichmäßig.',
 '2e0a30c6': 'Beginne mit Pupille und Auge, dann bau die Schuppen nach außen auf. Lass auf dem Augapfel ein '
             'helles, ungebranntes Licht.',
 'fea850e1': 'Stofffalten: Brenne den tiefen Teil jeder Falte dunkel und lass den erhabenen Teil hell. Folge '
             'der Falte mit langen Strichen.',
 '2fb5fd27': 'Äste und Wurzeln spiegeln sich. Brenne einen Ast, dann die passende Wurzel, damit beide Seiten '
             'im Gleichgewicht bleiben.',
 '3b9b4b80': 'Brenne die langen Schwungfedern mit jeweils einem ruhigen Strich. Kurze, abgehackte Striche '
             'wirken auf großen Federn unordentlich.',
 '003d8f90': 'Der wirbelnde Himmel braucht Geduld: Brenne die Wirbel mit langen, gebogenen Strichen, alle in '
             'dieselbe Richtung.',
 '9876608e': 'Halte die Sterne um den Steinbock hell. Ein dunkles Tier auf hellem Hintergrund zeigt die '
             'Bewegung am besten.',
 '77befcd9': 'Brenne zuerst die großen Schatten mit der Schattierspitze, dann Fellstriche mit der '
             'Schreibspitze darüber. Halte das Gesicht heller als den Körper.',
 '2cb6b186': 'Brenne die Tigerstreifen mit Zugstrichen in Fellrichtung, nie als flach gefüllte Formen.',
 '50c7c7c1': 'Lass den Vollmond als blankes Holz stehen. Ein weicher Ring aus Punkten drumherum lässt ihn '
             'leuchten.',
 '82717b4a': 'Bärenfell ist dicht: Nimm längere, sich überlappende Zugstriche und bau die dunklen Bereiche '
             'in drei oder vier hellen Schichten auf.',
 '1d2a057f': 'Halte die Blüten heller als den Schmetterling, damit er klar das Hauptmotiv ist.',
 'd9f5a6ca': 'Kräftige Formen wie diese wirken am besten mit glatter, gleichmäßiger Schattierung. Nimm die '
             'Schattierspitze bei niedriger Hitze und fülle langsam in kleinen Kreisen.',
 '9b80fd97': 'Schattiere das offene Maul in Schichten. Lass die Zähne als blankes Holz mit einer dünnen '
             'dunklen Kontur für den stärksten Kontrast.',
 '64d7d37c': 'Die Mähne besteht aus vielen Locken. Brenne jede Locke an der Innenseite der Biegung dunkler '
             'und lass sie zur Spitze hin auslaufen.',
 'd02ed807': 'Schattiere die Blüten sanft und spar die dunkelsten Töne für das Auge und den Schnabelrand des '
             'Adlers auf.',
 '3152be88': 'Brenne den Umriss mit gleichmäßigem Tempo, damit die Linienstärke nie wechselt. Fülle die '
             'Formen dann mit glatter, flacher Schattierung.'}

STRINGS = {
    "Don't cut up your book":
        'Schneide dein Buch nicht auseinander',
    'Free printable patterns':
        'Vorlagen gratis zum Ausdrucken',
    'Every pattern in this book is also available as a <b>printable PDF</b>. Print a pattern at any size, as many times as you like, and keep this book whole for reference.':
        'Jede Vorlage in diesem Buch gibt es auch als <b>PDF zum Ausdrucken</b>. Drucke eine Vorlage in jeder Größe und so oft du willst, und lass dein Buch zum Nachschlagen ganz.',
    '<b>Bonus:</b> the download also includes {0} extra wildlife and practice designs that are not printed in this book.':
        '<b>Bonus:</b> Der Download enthält außerdem {0} zusätzliche Tier- und Übungsmotive, die nicht in diesem Buch gedruckt sind.',
    'Scan the code with your phone camera to download it:':
        'Scanne den Code mit der Kamera deines Handys, um es herunterzuladen:',
    'Printing tips':
        'Tipps zum Drucken',
    'Print on plain paper at 100% ("actual size") for the size shown in the book. To fit a smaller or larger board, use the scale setting of your printer or a copy shop: 80% for a smaller piece, 120 to 150% for a bigger one. Measure your board first, then choose the size.':
        'Drucke auf normalem Papier mit 100 % („tatsächliche Größe“), um die Größe aus dem Buch zu erhalten. Für ein kleineres oder größeres Brett nutzt du die Skalierung deines Druckers oder eines Copyshops: 80 % für ein kleineres Stück, 120 bis 150 % für ein größeres. Miss zuerst dein Brett aus und wähle dann die Größe.',
    'You may also photocopy a pattern for your own use. The patterns are printed on one side only, so you can carefully cut along the inner margin if you prefer.':
        'Du darfst eine Vorlage auch für den eigenen Gebrauch kopieren. Die Vorlagen sind nur einseitig gedruckt, du kannst sie also auch vorsichtig am inneren Rand heraustrennen.',
    'Contents':
        'Inhalt',
    'How to use this book':
        'So benutzt du dieses Buch',
    'Part 1: Beginner guide':
        'Teil 1: Anfängerkurs',
    'What you need':
        'Was du brauchst',
    'Safety first':
        'Sicherheit zuerst',
    'Choosing your wood':
        'Das richtige Holz',
    'Preparing the surface':
        'Die Oberfläche vorbereiten',
    'Transferring a pattern':
        'Eine Vorlage übertragen',
    'Heat, speed and pressure':
        'Hitze, Tempo und Druck',
    'Six techniques to master':
        'Sechs Techniken, die du beherrschen solltest',
    'Building tone: light to dark':
        'Tonwerte aufbauen: von hell nach dunkel',
    'Your first burn, step by step':
        'Dein erstes Brandbild, Schritt für Schritt',
    'Fixing mistakes':
        'Fehler beheben',
    'Finishing and sealing':
        'Fertigstellen und versiegeln',
    'Part 2: Practice pages':
        'Teil 2: Übungsseiten',
    'Part 3: The patterns':
        'Teil 3: Die Vorlagen',
    'Patterns 1 to {0}, each with its Burn Guide':
        'Vorlagen 1 bis {0}, jede mit eigener Brennanleitung',
    'Index of all patterns':
        'Verzeichnis aller Vorlagen',
    'This book is made for people who have never held a wood burning pen, and for those who want to get better. It has three parts:':
        'Dieses Buch ist für alle, die noch nie einen Brennkolben in der Hand hatten, und für alle, die besser werden möchten. Es hat drei Teile:',
    '<b>Part 1, the beginner guide</b>, explains tools, wood, safety, transferring and the six techniques you need. Read it once before you start; come back to it any time.':
        '<b>Teil 1, der Anfängerkurs</b>, erklärt Werkzeug, Holz, Sicherheit, das Übertragen und die sechs Techniken, die du brauchst. Lies ihn einmal, bevor du anfängst, und schlag jederzeit wieder nach.',
    '<b>Part 2, practice pages</b>, are drills you transfer to scrap wood to learn control and tone.':
        '<b>Teil 2, die Übungsseiten</b>, sind Übungen, die du auf Restholz überträgst, um Kontrolle und Tonwerte zu lernen.',
    '<b>Part 3, {0} patterns</b>, each marked Easy, Medium or Advanced with dots. Every pattern has its own <b>Burn Guide</b> on the facing page: time, wood size, which tips to use, step-by-step instructions, a pro tip, and space for your own notes and heat settings.':
        '<b>Teil 3, {0} Vorlagen</b>, jede mit Punkten als Leicht, Mittel oder Fortgeschritten markiert. Jede Vorlage hat auf der gegenüberliegenden Seite ihre eigene <b>Brennanleitung</b>: Zeit, Holzgröße, passende Spitzen, Schritt-für-Schritt-Anleitung, ein Profi-Tipp und Platz für deine Notizen und Hitzeeinstellungen.',
    '<b>Difficulty</b>':
        '<b>Schwierigkeit</b>',
    '<b>{0}</b>: {1}':
        '<b>{0}</b>: {1}',
    '<b>About the shading in the patterns</b>':
        '<b>Zur Schattierung in den Vorlagen</b>',
    'The patterns are drawn the way they will be burned: dots (stippling), lines (hatching) and short strokes. You do not need to transfer every dot. Transfer the outlines and the main shadow edges, then keep the book open next to your board and copy the shading by eye.':
        'Die Vorlagen sind so gezeichnet, wie sie gebrannt werden: Punkte (Punktieren), Linien (Schraffieren) und kurze Striche. Du musst nicht jeden Punkt übertragen. Übertrage die Umrisse und die wichtigsten Schattenkanten, leg das Buch dann neben dein Brett und übernimm die Schattierung nach Augenmaß.',
    'Start here':
        'Hier anfangen',
    'Burn two or three Easy patterns before you try a Medium one, even if you have some experience. Every pen, tip and piece of wood behaves a little differently, and easy patterns teach you how yours behaves.':
        'Brenne zwei oder drei leichte Vorlagen, bevor du dich an eine mittlere wagst, auch wenn du schon etwas Erfahrung hast. Jeder Kolben, jede Spitze und jedes Stück Holz verhält sich etwas anders, und leichte Vorlagen zeigen dir, wie sich deine verhalten.',
    'Part 1 · Beginner guide':
        'Teil 1 · Anfängerkurs',
    '<b>The burner</b>':
        '<b>Das Brenngerät</b>',
    'Type':
        'Art',
    'What it is':
        'Was es ist',
    'Good for':
        'Gut für',
    'Solid-point pen':
        'Brennkolben mit fester Spitze',
    'Looks like a soldering iron. Screw-in brass tips. Often one fixed heat or a simple dial.':
        'Sieht aus wie ein Lötkolben. Einschraubbare Messingspitzen. Oft nur eine feste Hitze oder ein einfacher Regler.',
    'Low-cost start, bold lines, lettering, gourds.':
        'Günstiger Einstieg, kräftige Linien, Schrift, Kürbisse.',
    'Wire-nib burner':
        'Brandmalgerät mit Drahtspitzen',
    'A control box with a heat dial and light pens with thin wire tips. Heats and cools in seconds.':
        'Ein Steuergerät mit Hitzeregler und leichten Stiften mit dünnen Drahtspitzen. Heizt und kühlt in Sekunden.',
    'Fine detail, shading, everything in this book. Recommended.':
        'Feine Details, Schattierung, alles in diesem Buch. Empfohlen.',
    '<b>The tips you will use most</b>':
        '<b>Die Spitzen, die du am meisten brauchst</b>',
    'Tip':
        'Spitze',
    'Shape':
        'Form',
    'Use it for':
        'Wofür',
    'Writing / ball tip':
        'Schreib- / Kugelspitze',
    'A small round ball or loop':
        'Eine kleine runde Kugel oder Schlaufe',
    'Outlines, lettering, stippling, smooth curves in any direction.':
        'Umrisse, Schrift, Punktieren, weiche Kurven in jede Richtung.',
    'Shading tip':
        'Schattierspitze',
    'A flat spoon or paddle':
        'Ein flacher Löffel oder Spatel',
    'Soft, even tone over larger areas.':
        'Weicher, gleichmäßiger Ton auf größeren Flächen.',
    'Skew / knife tip':
        'Messerspitze',
    'A thin angled blade':
        'Eine dünne, schräge Klinge',
    'Crisp straight lines, fur and feather strokes, fine detail.':
        'Saubere gerade Linien, Fell- und Federstriche, feine Details.',
    'Universal tip':
        'Universalspitze',
    'A wedge (solid-point pens)':
        'Ein Keil (Brennkolben mit fester Spitze)',
    'Lines with the edge, shading with the flat side.':
        'Linien mit der Kante, Schattieren mit der flachen Seite.',
    '<b>Other supplies</b>':
        '<b>Weiteres Material</b>',
    'Wood: basswood rounds or boards (see page %d).':
        'Holz: Lindenholzscheiben oder -bretter (siehe Seite %d).',
    'Sandpaper in 220 and 320 or 400 grit, and a soft brush or cloth for dust.':
        'Schleifpapier mit Körnung 220 und 320 oder 400 sowie ein weicher Pinsel oder Lappen für den Staub.',
    "Graphite transfer paper (not carbon paper), a pencil, painter's tape and a ballpoint pen.":
        'Graphit-Transferpapier (kein Kohlepapier), ein Bleistift, Malerkrepp und ein Kugelschreiber.',
    'A kneaded or white eraser to remove pencil lines after burning.':
        'Ein Knet- oder weißer Radiergummi, um Bleistiftlinien nach dem Brennen zu entfernen.',
    'Needle-nose pliers to change hot tips, and a small fan or open window for ventilation.':
        'Eine Spitzzange zum Wechseln heißer Spitzen und ein kleiner Ventilator oder ein offenes Fenster zum Lüften.',
    'Fine sandpaper (600 grit or finer) or a leather strop to keep tips clean.':
        'Feines Schleifpapier (Körnung 600 oder feiner) oder ein Lederstreichriemen, um die Spitzen sauber zu halten.',
    'A wood burning tip reaches several hundred degrees. A few simple habits keep you safe:':
        'Eine Brennspitze wird mehrere hundert Grad heiß. Ein paar einfache Gewohnheiten schützen dich:',
    '<b>Always use the stand.</b> Put the pen in its stand every time you stop, even for a second.':
        '<b>Benutze immer den Ständer.</b> Stell den Kolben jedes Mal in den Ständer, wenn du aufhörst, auch nur für eine Sekunde.',
    '<b>Ventilate.</b> Work near an open window or let a small fan blow the smoke away from your face, not toward it. Take breaks.':
        '<b>Lüften.</b> Arbeite an einem offenen Fenster oder lass einen kleinen Ventilator den Rauch von deinem Gesicht wegblasen, nicht zu dir hin. Mach Pausen.',
    '<b>Burn only natural wood.</b> Never burn painted, varnished, pressure-treated wood, MDF, particleboard or plastic. They give off harmful fumes.':
        '<b>Brenne nur naturbelassenes Holz.</b> Brenne nie lackiertes, gestrichenes oder druckimprägniertes Holz, MDF, Spanplatten oder Kunststoff. Sie geben schädliche Dämpfe ab.',
    '<b>Change tips safely.</b> Turn the unit off and use pliers. Tips stay hot for a while.':
        '<b>Spitzen sicher wechseln.</b> Schalte das Gerät aus und benutze eine Zange. Die Spitzen bleiben eine Weile heiß.',
    '<b>Protect your table.</b> Work on a heat-resistant surface and keep paper and cloth away from the stand.':
        '<b>Schütze deinen Tisch.</b> Arbeite auf einer hitzebeständigen Unterlage und halte Papier und Stoff vom Ständer fern.',
    '<b>Unplug when done</b> and store the burner out of reach of children and pets.':
        '<b>Nach der Arbeit Stecker ziehen</b> und das Gerät außer Reichweite von Kindern und Haustieren aufbewahren.',
    '<b>Watch your hand.</b> Hold the pen by the grip, not near the tip. Some pens get warm with long use: rest and let it cool.':
        '<b>Achte auf deine Hand.</b> Halte den Kolben am Griff, nicht nahe der Spitze. Manche Kolben werden bei langer Arbeit warm: Mach eine Pause und lass ihn abkühlen.',
    'Comfort tip':
        'Tipp für bequemes Arbeiten',
    'Rest your hand on a folded paper towel while you work. It keeps sweat and skin oils off the wood, which can cause blotchy burning, and it protects your finished areas.':
        'Leg deine Hand beim Arbeiten auf ein gefaltetes Küchenpapier. So kommen Schweiß und Hautfett nicht aufs Holz, die fleckiges Brennen verursachen können, und deine fertigen Stellen bleiben geschützt.',
    '<b>Before every session</b>':
        '<b>Vor jeder Sitzung</b>',
    'Window open or fan on':
        'Fenster offen oder Ventilator an',
    'Stand in place, cord out of the way':
        'Ständer an seinem Platz, Kabel aus dem Weg',
    'Pliers and a cleaned tip ready':
        'Zange und saubere Spitze bereit',
    'Scrap wood ready for a test burn':
        'Restholz für einen Probebrand bereit',
    'Tea or water out of elbow reach':
        'Tee oder Wasser außer Reichweite des Ellbogens',
    'The right wood makes burning easy. Look for wood that is light in color, smooth, with fine and even grain.':
        'Mit dem richtigen Holz gelingt das Brennen leicht. Such dir helles, glattes Holz mit feiner, gleichmäßiger Maserung.',
    'Wood':
        'Holz',
    'How it burns':
        'Wie es brennt',
    'Rating for beginners':
        'Bewertung für Anfänger',
    'Basswood (linden)':
        'Linde',
    'Soft, pale, very even grain. Burns smooth and predictable. Rounds with bark are easy to find.':
        'Weich, hell, sehr gleichmäßige Maserung. Brennt glatt und berechenbar. Scheiben mit Rinde sind leicht zu finden.',
    '5 of 5: best choice':
        '5 von 5: beste Wahl',
    'Birch plywood':
        'Birkensperrholz',
    'Pale and smooth, cheap, good for practice. The thin top layer can burn through if you press hard.':
        'Hell und glatt, günstig, gut zum Üben. Die dünne Deckschicht kann durchbrennen, wenn du fest drückst.',
    '4 of 5: great for practice':
        '4 von 5: ideal zum Üben',
    'Poplar':
        'Pappel',
    'Light and fairly even, but may have green or grey streaks.':
        'Hell und recht gleichmäßig, kann aber grüne oder graue Streifen haben.',
    '3 of 5: good':
        '3 von 5: gut',
    'Maple':
        'Ahorn',
    'Hard and very pale. Needs more heat and patience, gives crisp detail.':
        'Hart und sehr hell. Braucht mehr Hitze und Geduld, ergibt gestochen scharfe Details.',
    '3 of 5: for later':
        '3 von 5: für später',
    'Pine':
        'Kiefer',
    'Soft and hard rings side by side and sticky resin. Lines wander and smoke.':
        'Weiche und harte Jahresringe nebeneinander und klebriges Harz. Linien verlaufen und es raucht.',
    '1 of 5: avoid at first':
        '1 von 5: anfangs meiden',
    'Oak, ash':
        'Eiche, Esche',
    'Open grain with deep pores. Fine lines skip.':
        'Offene Maserung mit tiefen Poren. Feine Linien setzen aus.',
    '<b>Other surfaces you can burn</b>':
        '<b>Andere Materialien, auf denen du brennen kannst</b>',
    'Cork coasters, natural leather (vegetable-tanned only), dried gourds, unfinished wooden spoons and cutting boards (burn on the back, not the cutting side), and thick watercolor paper.':
        'Kork-Untersetzer, naturbelassenes Leder (nur pflanzlich gegerbt), getrocknete Kürbisse, unbehandelte Holzlöffel und Schneidebretter (auf der Rückseite brennen, nicht auf der Schneidefläche) und dickes Aquarellpapier.',
    'Choosing a board':
        'Ein Brett auswählen',
    "Hold the board flat to a window and look across it. Pick one without dark streaks, cracks or knots in the area where your design will go. Check the size you need on each pattern's Burn Guide.":
        'Halte das Brett flach gegen ein Fenster und schau darüber. Nimm eines ohne dunkle Streifen, Risse oder Äste an der Stelle, wo dein Motiv hinkommt. Die nötige Größe findest du in der Brennanleitung jeder Vorlage.',
    '<b>Where to find wood</b>':
        '<b>Wo du Holz findest</b>',
    'Craft stores and online shops sell basswood rounds ("live edge" slices with bark) and smooth basswood boards in many sizes. Hardware stores sell birch plywood: ask for a cabinet grade with a smooth face. Buy a few extra small pieces for testing.':
        'Bastelläden und Onlineshops verkaufen Lindenholzscheiben (Baumscheiben mit Rinde) und glatte Lindenholzbretter in vielen Größen. Im Baumarkt gibt es Birkensperrholz: Frag nach Möbelqualität mit glatter Oberfläche. Kauf ein paar kleine Stücke zusätzlich zum Testen.',
    'Smooth wood is the secret to clean lines. On rough wood the tip catches and skips.':
        'Glattes Holz ist das Geheimnis sauberer Linien. Auf rauem Holz bleibt die Spitze hängen und springt.',
    '<b>Sand with the grain</b> using 220 grit on a sanding block. Use light, even strokes.':
        '<b>Schleife in Faserrichtung</b> mit Körnung 220 auf einem Schleifklotz. Arbeite mit leichten, gleichmäßigen Bewegungen.',
    '<b>Finish with 320 or 400 grit</b> until the surface feels silky.':
        '<b>Mit Körnung 320 oder 400 nachschleifen</b>, bis sich die Oberfläche seidig anfühlt.',
    '<b>Optional, for the smoothest surface:</b> wipe the board with a damp cloth, let it dry, and sand lightly again. This removes fibers that would stand up later.':
        '<b>Optional, für die glatteste Oberfläche:</b> Wisch das Brett mit einem feuchten Tuch ab, lass es trocknen und schleife noch einmal leicht. So entfernst du Fasern, die sich sonst später aufstellen.',
    '<b>Remove all dust</b> with a soft brush or a dry cloth.':
        '<b>Entferne allen Staub</b> mit einem weichen Pinsel oder einem trockenen Tuch.',
    '<b>Check under side light.</b> Hold a lamp low to the side. Scratches and bumps cast shadows: sand them out now.':
        '<b>Im Streiflicht prüfen.</b> Halte eine Lampe flach von der Seite. Kratzer und Unebenheiten werfen Schatten: Schleif sie jetzt weg.',
    '<b>Test on the back.</b> Burn a few lines on the back or the edge to feel how this piece of wood reacts.':
        '<b>Auf der Rückseite testen.</b> Brenne ein paar Linien auf die Rückseite oder die Kante, um zu spüren, wie dieses Holz reagiert.',
    'Plan the placement':
        'Die Platzierung planen',
    'Lay a paper copy of the pattern on the board before transferring. Move it around until it sits well, away from knots and cracks, and with room for a hanging hole or a name if you want one.':
        'Leg vor dem Übertragen eine Papierkopie der Vorlage auf das Brett. Verschieb sie, bis sie gut sitzt, weg von Ästen und Rissen, mit Platz für ein Aufhängeloch oder einen Namen, wenn du möchtest.',
    '<b>Keep it clean</b>':
        '<b>Sauber bleiben</b>',
    'Wash your hands before you start, and avoid hand cream. Graphite smudges can be lifted with a kneaded eraser before burning; once burned over, they stay. Store prepared boards flat in a dry place.':
        'Wasch dir vor dem Start die Hände und verzichte auf Handcreme. Graphitflecken kannst du vor dem Brennen mit einem Knetradiergummi abnehmen; einmal überbrannt, bleiben sie. Bewahre vorbereitete Bretter flach und trocken auf.',
    'You only need to transfer <b>outlines and the main shadow edges</b>. Shading is added by eye.':
        'Du musst nur <b>die Umrisse und die wichtigsten Schattenkanten</b> übertragen. Die Schattierung kommt nach Augenmaß dazu.',
    'tape: hinge on top':
        'Klebeband: oben als Scharnier',
    'pattern (face up)':
        'Vorlage (Bildseite oben)',
    'graphite paper':
        'Graphitpapier',
    'wood (sanded)':
        'Holz (geschliffen)',
    '<b>Method 1: graphite transfer paper</b> (easiest)':
        '<b>Methode 1: Graphit-Transferpapier</b> (am einfachsten)',
    'Tape the pattern to the board along the top edge only, so it works like a hinge.':
        'Kleb die Vorlage nur an der Oberkante auf das Brett, damit sie wie ein Scharnier funktioniert.',
    'Slide graphite paper, dark side down, under the pattern.':
        'Schieb das Graphitpapier mit der dunklen Seite nach unten unter die Vorlage.',
    'Trace the lines with a ballpoint pen and light pressure. Lift a corner now and then to check.':
        'Fahr die Linien mit einem Kugelschreiber und leichtem Druck nach. Heb ab und zu eine Ecke an, um zu prüfen.',
    '<b>Method 2: pencil rub-on</b> (no special paper)':
        '<b>Methode 2: Bleistift-Abrieb</b> (ohne Spezialpapier)',
    'Turn the printed pattern over and cover the back of the lines with a soft pencil (2B to 6B).':
        'Dreh die gedruckte Vorlage um und bedecke die Rückseite der Linien mit einem weichen Bleistift (2B bis 6B).',
    'Tape it face up on the board and trace the lines. The graphite on the back transfers to the wood.':
        'Kleb sie mit der Bildseite nach oben auf das Brett und fahr die Linien nach. Der Graphit auf der Rückseite überträgt sich aufs Holz.',
    '<b>Method 3: heat transfer</b> (for solid-point pens)':
        '<b>Methode 3: Wärmeübertragung</b> (für Brennkolben mit fester Spitze)',
    'Print a <b>mirrored</b> copy on a laser printer (inkjet does not work). Tape it face down and rub it with a transfer tip at low heat; the toner melts onto the wood. Practice on scrap first.':
        'Drucke eine <b>gespiegelte</b> Kopie mit einem Laserdrucker (Tintenstrahl funktioniert nicht). Kleb sie mit der Bildseite nach unten auf und reibe mit einer Transferspitze bei niedriger Hitze darüber; der Toner schmilzt aufs Holz. Erst an Restholz üben.',
    'Avoid carbon paper':
        'Kein Kohlepapier',
    'Office carbon paper leaves waxy ink that does not erase and can bleed into the wood when heated. Use graphite paper and erase leftover lines after burning.':
        'Büro-Kohlepapier hinterlässt wachsartige Farbe, die sich nicht radieren lässt und beim Erhitzen ins Holz laufen kann. Nimm Graphitpapier und radiere übrige Linien nach dem Brennen weg.',
    'Which method?':
        'Welche Methode?',
    'Best when':
        'Am besten, wenn',
    'Graphite paper':
        'Graphitpapier',
    'You are starting out, or the wood is light in color. Fast and clean.':
        'Du gerade anfängst oder das Holz hell ist. Schnell und sauber.',
    'Pencil rub-on':
        'Bleistift-Abrieb',
    'You have no transfer paper, or the pattern is small.':
        'Du kein Transferpapier hast oder die Vorlage klein ist.',
    'Heat transfer':
        'Wärmeübertragung',
    'You use a solid-point pen and want very precise lines.':
        'Du einen Brennkolben mit fester Spitze benutzt und sehr präzise Linien willst.',
    'How dark a mark gets depends on three things. Learn to control them and you can burn anything:':
        'Wie dunkel ein Strich wird, hängt von drei Dingen ab. Wenn du sie beherrschst, kannst du alles brennen:',
    '<b>Heat:</b> higher heat burns darker, but too much heat makes halos and rough lines.':
        '<b>Hitze:</b> Mehr Hitze brennt dunkler, aber zu viel Hitze erzeugt Höfe und raue Linien.',
    '<b>Speed:</b> moving slowly burns darker, moving quickly burns lighter. Speed is your main control.':
        '<b>Tempo:</b> Langsame Bewegung brennt dunkler, schnelle Bewegung heller. Das Tempo ist dein wichtigster Regler.',
    '<b>Pressure:</b> press lightly, like writing with a soft pencil. Let the heat do the work. Pressing hard digs grooves and bends wire tips.':
        '<b>Druck:</b> Drück leicht, wie beim Schreiben mit einem weichen Bleistift. Lass die Hitze arbeiten. Starker Druck gräbt Rillen und verbiegt Drahtspitzen.',
    '<b>Starting settings</b> (wire-nib burner with a 1 to 10 dial)':
        '<b>Starteinstellungen</b> (Brandmalgerät mit Drahtspitzen und Regler von 1 bis 10)',
    'Goal':
        'Ziel',
    'Heat':
        'Hitze',
    'Speed':
        'Tempo',
    'Very light tone':
        'Sehr heller Ton',
    '2 to 3':
        '2 bis 3',
    'Fast':
        'Schnell',
    'Light to medium shading':
        'Helle bis mittlere Schattierung',
    '3 to 5':
        '3 bis 5',
    'Medium':
        'Mittel',
    'Outlines':
        'Umrisse',
    '4 to 6':
        '4 bis 6',
    'Steady':
        'Gleichmäßig',
    'Writing tip':
        'Schreibspitze',
    'Dark accents':
        'Dunkle Akzente',
    '6 to 7':
        '6 bis 7',
    'Slow':
        'Langsam',
    'Writing or shading tip':
        'Schreib- oder Schattierspitze',
    'Fine fur and feather strokes':
        'Feine Fell- und Federstriche',
    'Quick flicks':
        'Schnelle Schwünge',
    'Skew tip':
        'Messerspitze',
    "Every burner, tip and board is different, so these are only starting points. Test on scrap from the same board and write your best settings in the <b>Burn notes</b> on each pattern's guide page.":
        'Jedes Gerät, jede Spitze und jedes Brett ist anders, das sind also nur Startwerte. Teste an Restholz vom selben Brett und notiere deine besten Einstellungen in den <b>Brennnotizen</b> auf der Anleitungsseite jeder Vorlage.',
    'Layers beat heat':
        'Schichten schlagen Hitze',
    'For a dark area, make several light passes instead of one hot, slow pass. Layers give a smooth, rich tone. One hot pass gives a scorched, uneven patch that is hard to fix.':
        'Für eine dunkle Fläche brenne lieber mehrere helle Durchgänge statt eines heißen, langsamen. Schichten ergeben einen glatten, satten Ton. Ein heißer Durchgang hinterlässt eine verkohlte, ungleichmäßige Stelle, die sich schwer korrigieren lässt.',
    'Every pattern in this book is made from these six marks. The light-to-dark swatches show how each one builds tone.':
        'Jede Vorlage in diesem Buch besteht aus diesen sechs Strichen. Die Felder von hell nach dunkel zeigen, wie jeder davon Tonwerte aufbaut.',
    'Line work':
        'Linienarbeit',
    'Thin, medium and bold lines. Vary the weight: bold for outer edges, thin for details.':
        'Dünne, mittlere und kräftige Linien. Wechsle die Stärke: kräftig für Außenkanten, dünn für Details.',
    'Stippling':
        'Punktieren',
    'Dots made by touching and lifting the writing tip. More dots, closer together, make darker tones. Great for skies and soft shadows.':
        'Punkte, die durch Aufsetzen und Abheben der Schreibspitze entstehen. Mehr Punkte, enger gesetzt, ergeben dunklere Töne. Ideal für Himmel und weiche Schatten.',
    'Hatching':
        'Schraffieren',
    'Parallel lines. Closer lines give darker tones. Follow the shape of the object.':
        'Parallele Linien. Engere Linien ergeben dunklere Töne. Folge der Form des Objekts.',
    'Crosshatching':
        'Kreuzschraffur',
    'A second layer of lines crossing the first. Used for the deepest shadows.':
        'Eine zweite Lage Linien, die die erste kreuzt. Für die tiefsten Schatten.',
    'Pull strokes':
        'Zugstriche',
    'Short strokes that start dark and flick out light. Lift the pen while still moving. For fur, feathers, grass and hair.':
        'Kurze Striche, die dunkel beginnen und hell auslaufen. Heb den Kolben an, während er sich noch bewegt. Für Fell, Federn, Gras und Haare.',
    'Scumbling':
        'Kringeln',
    'Tiny overlapping circles. Gives a soft, rough texture for stone, bark, seeds and backgrounds.':
        'Winzige, sich überlappende Kreise. Ergibt eine weiche, raue Struktur für Stein, Rinde, Samen und Hintergründe.',
    '<b>{0}</b>':
        '<b>{0}</b>',
    'A burn looks three-dimensional when it has a full range of tones: bare-wood highlights, soft middle tones and a few deep darks. A <b>value scale</b> is your map:':
        'Ein Brandbild wirkt dreidimensional, wenn es alle Tonwerte hat: Lichter aus blankem Holz, weiche Mitteltöne und ein paar tiefe Dunkelstellen. Eine <b>Tonwertskala</b> ist deine Landkarte:',
    'white':
        'weiß',
    'light':
        'hell',
    'medium':
        'mittel',
    'dark':
        'dunkel',
    'darkest':
        'am dunkelsten',
    '<b>Decide where the light comes from</b> before you start (usually the top left). Shadows fall on the opposite side.':
        '<b>Leg fest, woher das Licht kommt</b>, bevor du anfängst (meist von oben links). Schatten fallen auf die gegenüberliegende Seite.',
    '<b>Save the highlights.</b> Bare wood is your brightest white. Once it is burned, it cannot be made lighter, so leave highlights untouched from the start.':
        '<b>Spar die Lichter aus.</b> Blankes Holz ist dein hellstes Weiß. Einmal gebrannt, lässt es sich nicht mehr aufhellen, also lass Lichter von Anfang an unberührt.',
    '<b>Build up slowly.</b> Shade the whole shadow area with one light layer, then add a second layer to the darker part, and a third only to the darkest part.':
        '<b>Langsam aufbauen.</b> Schattiere die ganze Schattenfläche mit einer hellen Schicht, dann eine zweite Schicht auf den dunkleren Teil und eine dritte nur auf den dunkelsten.',
    '<b>Blend the edges.</b> Finish each shaded area with a lighter, faster pass where it meets a lighter area, so there are no hard steps.':
        '<b>Kanten verblenden.</b> Beende jede schattierte Fläche mit einem helleren, schnelleren Durchgang dort, wo sie an eine hellere Fläche grenzt, damit keine harten Stufen entstehen.',
    '<b>Step back.</b> Look at your piece from two meters away every 20 minutes. Tone is easier to judge from a distance.':
        '<b>Tritt zurück.</b> Betrachte dein Stück alle 20 Minuten aus zwei Metern Abstand. Tonwerte lassen sich aus der Entfernung besser beurteilen.',
    'Squint test':
        'Blinzeltest',
    'Half-close your eyes and compare your board to the pattern. Squinting hides the detail and shows only light and dark, so you will quickly see which areas need another layer.':
        'Kneif die Augen halb zu und vergleiche dein Brett mit der Vorlage. Beim Blinzeln verschwinden die Details und du siehst nur Hell und Dunkel. So erkennst du schnell, welche Stellen noch eine Schicht brauchen.',
    'We suggest the <b>Monarch on Milkweed</b> (pattern 5) as a first project. Plan about an hour.':
        'Als erstes Projekt empfehlen wir den <b>Monarchfalter auf Seidenpflanze</b> (Vorlage 5). Plane etwa eine Stunde ein.',
    '<b>Prepare.</b> Sand a small basswood round and remove the dust. Open a window.':
        '<b>Vorbereiten.</b> Schleif eine kleine Lindenholzscheibe und entferne den Staub. Öffne ein Fenster.',
    '<b>Transfer</b> the outline with graphite paper. Erase any smudges with a kneaded eraser.':
        '<b>Übertrage</b> den Umriss mit Graphitpapier. Entferne Flecken mit einem Knetradiergummi.',
    '<b>Warm up.</b> Fit the writing tip, set the heat to about 4 and burn a few lines and dots on scrap or on the back.':
        '<b>Aufwärmen.</b> Setz die Schreibspitze ein, stell die Hitze auf etwa 4 und brenne ein paar Linien und Punkte auf Restholz oder auf die Rückseite.',
    '<b>Hold the pen like a pencil</b>, a little further back than usual. Rest your hand on a paper towel.':
        '<b>Halte den Kolben wie einen Bleistift</b>, etwas weiter hinten als gewohnt. Leg deine Hand auf ein Küchenpapier.',
    '<b>Burn the outlines.</b> Start moving before the tip touches the wood and keep moving as you lift it, like a plane landing and taking off. This avoids dark dots at the start and end of each line.':
        '<b>Brenne die Umrisse.</b> Beweg dich schon, bevor die Spitze das Holz berührt, und bleib in Bewegung, während du sie abhebst, wie ein Flugzeug bei Landung und Start. So vermeidest du dunkle Punkte am Anfang und Ende jeder Linie.',
    '<b>Turn the board, not your hand.</b> Always pull the pen toward you in a comfortable direction.':
        '<b>Dreh das Brett, nicht deine Hand.</b> Zieh den Kolben immer in einer bequemen Richtung zu dir hin.',
    '<b>Burn with the grain when you can.</b> Going across the grain the tip bumps over hard rings; slow down a little there.':
        '<b>Brenne wenn möglich mit der Maserung.</b> Quer zur Maserung holpert die Spitze über harte Jahresringe; werde dort etwas langsamer.',
    '<b>Add shading</b> with the shading tip at low heat, close to the body, fading out toward the wing edges.':
        '<b>Schattierung hinzufügen</b> mit der Schattierspitze bei niedriger Hitze, nah am Körper, zu den Flügelrändern hin auslaufend.',
    '<b>Clean the tip</b> every few minutes: let it cool a moment and wipe it on fine sandpaper or a leather strop. A dirty tip burns unevenly.':
        '<b>Reinige die Spitze</b> alle paar Minuten: Lass sie kurz abkühlen und wisch sie an feinem Schleifpapier oder einem Lederriemen ab. Eine schmutzige Spitze brennt ungleichmäßig.',
    '<b>Let it cool, erase</b> the leftover pencil lines and admire your first burn!':
        '<b>Abkühlen lassen, radieren</b>: Entferne die übrigen Bleistiftlinien und bewundere dein erstes Brandbild!',
    'Wrong: tip stopped on the wood, leaving dark blobs at both ends':
        'Falsch: Spitze stand auf dem Holz, dunkle Kleckse an beiden Enden',
    'Right: moving while touching down and lifting, leaving clean tapered ends':
        'Richtig: in Bewegung aufsetzen und abheben, saubere, spitz zulaufende Enden',
    'Everyone makes mistakes. Most of them can be fixed or hidden:':
        'Jeder macht Fehler. Die meisten lassen sich beheben oder verstecken:',
    'Problem':
        'Problem',
    'Why it happens':
        'Warum es passiert',
    'How to fix it':
        'So behebst du es',
    'Dark dots at the start or end of lines':
        'Dunkle Punkte am Anfang oder Ende von Linien',
    'The tip rested on the wood before moving or after stopping.':
        'Die Spitze lag vor dem Losfahren oder nach dem Anhalten auf dem Holz.',
    'Touch down and lift off while moving. Practice on scrap.':
        'In Bewegung aufsetzen und abheben. An Restholz üben.',
    'Line is too dark or wide':
        'Linie zu dunkel oder zu breit',
    'Heat too high or moving too slowly.':
        'Hitze zu hoch oder zu langsame Bewegung.',
    'Scrape lightly with a craft knife blade held flat, then sand with fine paper.':
        'Mit einer flach gehaltenen Bastelmesserklinge leicht abschaben, dann mit feinem Papier schleifen.',
    'Line is uneven or shaky':
        'Linie ungleichmäßig oder zittrig',
    'Wrist too stiff, or going against a hard grain ring.':
        'Handgelenk zu steif oder gegen einen harten Jahresring gearbeitet.',
    'Move from the elbow, turn the board, slow down across the grain.':
        'Aus dem Ellbogen bewegen, das Brett drehen, quer zur Maserung langsamer werden.',
    'Shading is blotchy':
        'Schattierung ist fleckig',
    'Too much heat, dirty tip, or hand oils on the wood.':
        'Zu viel Hitze, schmutzige Spitze oder Hautfett auf dem Holz.',
    'Lower the heat, clean the tip and add more light layers.':
        'Hitze senken, Spitze reinigen und mehr helle Schichten auftragen.',
    'Halo of brown around a line':
        'Brauner Hof um eine Linie',
    'Heat too high for this wood.':
        'Hitze zu hoch für dieses Holz.',
    'Turn the heat down. Light halos sand away.':
        'Hitze herunterdrehen. Leichte Höfe lassen sich wegschleifen.',
    'Pencil lines will not erase':
        'Bleistiftlinien lassen sich nicht radieren',
    'Graphite was pressed in or burned over.':
        'Graphit wurde eingedrückt oder überbrannt.',
    'Use a kneaded eraser, then sand very lightly with 400 grit.':
        'Knetradiergummi benutzen, dann ganz leicht mit Körnung 400 schleifen.',
    'Wire tip bends or stops heating':
        'Drahtspitze verbiegt sich oder heizt nicht mehr',
    'Pressing too hard, or the tip is loose.':
        'Zu fester Druck oder die Spitze sitzt locker.',
    'Press lightly. Check the screw contacts and replace worn tips.':
        'Leicht drücken. Schraubkontakte prüfen und abgenutzte Spitzen ersetzen.',
    "When it can't be fixed":
        'Wenn es sich nicht beheben lässt',
    'Change the design instead. A dark spot can become a shadow, a leaf, a knot in the wood or a few extra stars. Nobody but you knows what the pattern looked like.':
        'Ändere stattdessen das Motiv. Ein dunkler Fleck kann zum Schatten, zu einem Blatt, einem Ast im Holz oder ein paar zusätzlichen Sternen werden. Niemand außer dir weiß, wie die Vorlage aussah.',
    'A finish protects your work and makes the burned tones look richer.':
        'Ein Finish schützt deine Arbeit und lässt die gebrannten Töne satter wirken.',
    '<b>Erase</b> any transfer lines and sand the unburned areas very lightly with 400 grit. Brush off the dust.':
        '<b>Radiere</b> alle Übertragungslinien weg und schleife die ungebrannten Stellen ganz leicht mit Körnung 400. Bürste den Staub ab.',
    '<b>Optional color:</b> add watercolor, watercolor pencils or thinned acrylics now, before sealing.':
        '<b>Optional Farbe:</b> Trag jetzt, vor dem Versiegeln, Aquarellfarbe, Aquarellstifte oder verdünnte Acrylfarbe auf.',
    '<b>Seal</b> with one of the finishes below. Test on scrap first: some finishes darken the wood.':
        '<b>Versiegle</b> mit einem der Finishs unten. Erst an Restholz testen: Manche Finishs dunkeln das Holz nach.',
    '<b>Add a hanger</b> on the back (a sawtooth hanger or a drilled hole with a ribbon) once it is dry.':
        '<b>Bring eine Aufhängung an</b> der Rückseite an (einen Zackenaufhänger oder ein gebohrtes Loch mit Band), sobald alles trocken ist.',
    'Finish':
        'Finish',
    'Look':
        'Wirkung',
    'Best for':
        'Am besten für',
    'Clear matte or satin spray':
        'Klarer Matt- oder Seidenmattlack (Spray)',
    'Natural, does not yellow much':
        'Natürlich, vergilbt kaum',
    'Wall art, plaques, ornaments. Use thin coats.':
        'Wandbilder, Schilder, Anhänger. In dünnen Schichten auftragen.',
    'Danish oil or tung oil':
        'Dänisches Öl oder Tungöl',
    'Warm, deepens the wood color':
        'Warm, vertieft die Holzfarbe',
    'Boards, boxes, rustic pieces.':
        'Bretter, Kästchen, rustikale Stücke.',
    'Beeswax or furniture wax':
        'Bienenwachs oder Möbelwachs',
    'Soft, natural sheen':
        'Weicher, natürlicher Glanz',
    'Spoons and items that are handled often.':
        'Löffel und Dinge, die oft in die Hand genommen werden.',
    'Spar urethane':
        'Bootslack',
    'Glossy, very tough':
        'Glänzend, sehr widerstandsfähig',
    'Outdoor signs.':
        'Schilder für draußen.',
    '<b>Gift ideas</b>':
        '<b>Geschenkideen</b>',
    'House signs with a family name (see the frame patterns), coasters, recipe boards, keepsake boxes, Christmas ornaments on small rounds, pet memorial plaques, bookmarks on thin veneer, and personalized wedding or birth signs.':
        'Türschilder mit Familiennamen (siehe die Rahmenvorlagen), Untersetzer, Rezeptbretter, Erinnerungskästchen, Weihnachtsanhänger auf kleinen Baumscheiben, Gedenktafeln für Haustiere, Lesezeichen aus dünnem Furnier und persönliche Schilder zur Hochzeit oder Geburt.',
    '<b>Caring for burned pieces</b>':
        '<b>Pflege gebrannter Stücke</b>',
    'Keep finished pieces out of strong direct sunlight: over the years, sun fades burned tones and yellows the wood. Dust with a soft dry cloth. Burned kitchen items should be hand-washed and oiled now and then, never put in the dishwasher.':
        'Halte fertige Stücke von starker direkter Sonne fern: Über die Jahre bleicht die Sonne gebrannte Töne aus und lässt das Holz vergilben. Mit einem weichen, trockenen Tuch abstauben. Gebrannte Küchenteile von Hand spülen und ab und zu ölen, nie in die Spülmaschine.',
    'Practice: line control':
        'Übung: Linienkontrolle',
    'Part 2 · Practice pages':
        'Teil 2 · Übungsseiten',
    'Transfer this page to a scrap board and burn over the grey lines. Try each row at three heat settings. Aim for even lines with clean ends.':
        'Übertrage diese Seite auf ein Restholz und brenne über die grauen Linien. Probier jede Reihe mit drei Hitzestufen. Ziel sind gleichmäßige Linien mit sauberen Enden.',
    'Straight lines':
        'Gerade Linien',
    'Long curves':
        'Lange Kurven',
    'Waves':
        'Wellen',
    'Zigzag':
        'Zickzack',
    'Loops':
        'Schlaufen',
    'Circles':
        'Kreise',
    'Dots in a row':
        'Punkte in einer Reihe',
    'Short flicks':
        'Kurze Schwünge',
    'Spirals':
        'Spiralen',
    'Practice: tones and textures':
        'Übung: Tonwerte und Strukturen',
    'Transfer the boxes to scrap wood. Fill each value scale from white to darkest using only the technique named. Compare them: which one gives you the smoothest steps?':
        'Übertrage die Kästchen auf Restholz. Fülle jede Tonwertskala von Weiß bis ganz dunkel nur mit der genannten Technik. Vergleiche sie: Welche ergibt die gleichmäßigsten Stufen?',
    'Shading tip (smooth)':
        'Schattierspitze (glatt)',
    'TEXTURE SAMPLER':
        'STRUKTURMUSTER',
    'Fur (pull strokes)':
        'Fell (Zugstriche)',
    'Feathers':
        'Federn',
    'Tree bark':
        'Baumrinde',
    'Stone (scumbling)':
        'Stein (Kringeln)',
    'Water':
        'Wasser',
    'Grass':
        'Gras',
    'PATTERN {0} OF {1}  ·  BURN GUIDE':
        'VORLAGE {0} VON {1}  ·  BRENNANLEITUNG',
    'TIME':
        'ZEIT',
    'BOARD SIZE':
        'BRETTGRÖSSE',
    'TIPS':
        'SPITZEN',
    'TECHNIQUES':
        'TECHNIKEN',
    'Step by step':
        'Schritt für Schritt',
    'Pro tip for this pattern':
        'Profi-Tipp für diese Vorlage',
    'MY BURN NOTES':
        'MEINE BRENNNOTIZEN',
    'Date':
        'Datum',
    'Board size':
        'Brettgröße',
    'Tips used':
        'Spitzen',
    'Heat: light':
        'Hitze: hell',
    'medium / dark':
        'mittel / dunkel',
    'Time spent':
        'Zeitaufwand',
    'Gift for':
        'Geschenk für',
    'page {0}':
        'Seite {0}',
    'Thank you':
        'Danke',
    'We hope this book helps you create pieces you are proud of, and gifts people will keep for years.':
        'Wir hoffen, dieses Buch hilft dir, Stücke zu gestalten, auf die du stolz bist, und Geschenke, die man jahrelang aufbewahrt.',
    'If it helped you, please consider leaving an honest review. Reviews help other beginners find the right book, and your feedback shapes the next edition.':
        'Wenn es dir geholfen hat, hinterlasse bitte eine ehrliche Bewertung. Bewertungen helfen anderen Anfängern, das richtige Buch zu finden, und dein Feedback prägt die nächste Ausgabe.',
    'Happy burning!':
        'Viel Freude beim Brennen!',
    'Scan the code with your phone camera to download every pattern in this book, plus the bonus designs, as a printable PDF.':
        'Scanne den Code mit der Kamera deines Handys, um jede Vorlage aus diesem Buch und die Bonusmotive als PDF zum Ausdrucken herunterzuladen.',
    'Copyright © {0}{1}. All rights reserved.':
        'Copyright © {0}{1}. Alle Rechte vorbehalten.',
    'You may trace, transfer and burn the patterns in this book for personal projects and for gifts, and you may sell items you burned yourself by hand. You may not copy, share or sell the patterns themselves, in print or digital form.':
        'Du darfst die Vorlagen in diesem Buch für private Projekte und Geschenke abpausen, übertragen und brennen, und du darfst Stücke verkaufen, die du selbst von Hand gebrannt hast. Die Vorlagen selbst darfst du weder gedruckt noch digital kopieren, weitergeben oder verkaufen.',
    '<b>Safety notice.</b> Wood burning uses tools that get extremely hot and produces smoke. Always follow the instructions that came with your tool, work in a ventilated area and keep tools away from children. The author is not responsible for any injury or damage that results from the use of the information in this book.':
        '<b>Sicherheitshinweis.</b> Bei der Brandmalerei werden Werkzeuge sehr heiß und es entsteht Rauch. Befolge immer die Anleitung deines Geräts, arbeite in einem gut belüfteten Raum und halte Werkzeuge von Kindern fern. Die Autorin bzw. der Autor haftet nicht für Verletzungen oder Schäden, die durch die Anwendung der Informationen in diesem Buch entstehen.',
    '<b>Bonus:</b> the download also includes extra designs that are not printed in this book.':
        '<b>Bonus:</b> Der Download enthält außerdem zusätzliche Motive, die nicht in diesem Buch gedruckt sind.',
    'Notes':
        'Notizen',
    '{0}: printable patterns':
        '{0}: Vorlagen zum Ausdrucken',
    'Bonus':
        'Bonus',
    '{0}{1}. {2}  ·  {3}  ·  personal use only':
        '{0}{1}. {2}  ·  {3}  ·  nur für den privaten Gebrauch',
    'Digital version + {0} bonus designs':
        'Digitale Version + {0} Bonusmotive',
    'Scan this code to get the digital version of every pattern in this book, plus {0} bonus designs.':
        'Scanne diesen Code für die digitale Version aller Vorlagen in diesem Buch, dazu {0} Bonusmotive.',
    '<b>Scan here for the digital version and the {0} bonus designs:</b>':
        '<b>Hier scannen für die digitale Version und die {0} Bonusmotive:</b>',
    '<b>The QR code for the digital version and the bonus designs is on the last page of this book (page {0}).</b>':
        '<b>Den QR-Code für die digitale Version und die Bonusmotive findest du auf der letzten Seite dieses Buches (Seite {0}).</b>',
}

# copyright page and two download codes
STRINGS.update({
    'Copyright and use':
        'Urheberrecht und Nutzung',
    'You may trace, transfer and burn the patterns in this book for personal projects and for gifts, and you may sell items you burned yourself by hand. You may not copy, share, sell or give away the patterns or the digital files, in print or digital form.':
        'Sie dürfen die Vorlagen aus diesem Buch für eigene Projekte und Geschenke abpausen, übertragen und brennen, und Sie dürfen Stücke verkaufen, die Sie selbst von Hand gebrannt haben. Sie dürfen die Vorlagen oder die digitalen Dateien nicht kopieren, teilen, verkaufen oder weitergeben, weder gedruckt noch digital.',
    'Every pattern in this book is also available as a <b>printable PDF</b>, plus {0} bonus designs that are not printed in this book. Print a pattern at any size, as many times as you like, and keep this book whole. <b>The download codes are on the last page of this book (page {1}).</b>':
        'Jede Vorlage aus diesem Buch gibt es auch als <b>PDF zum Ausdrucken</b>, dazu {0} Bonus-Motive, die nicht in diesem Buch gedruckt sind. Drucken Sie eine Vorlage in jeder Größe und so oft Sie möchten, und lassen Sie dieses Buch ganz. <b>Die Download-Codes finden Sie auf der letzten Seite dieses Buches (Seite {1}).</b>',
    'Scan a code with your phone camera to download every pattern in this book, plus {0} bonus designs. If the main download does not work, use the backup download.':
        'Scannen Sie einen Code mit der Kamera Ihres Handys, um jede Vorlage aus diesem Buch und {0} Bonus-Motive herunterzuladen. Wenn der Haupt-Download nicht funktioniert, nutzen Sie den Ersatz-Download.',
    'Main download':
        'Haupt-Download',
    'Backup download':
        'Ersatz-Download',
})
