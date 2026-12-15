"""Spanish edition of the book. Used by build_book.py --lang es.

STRINGS maps the English text in build_book.py to its translation; the other
tables translate the data in patterns.py."""

TITLE = 'Plantillas de pirografía'
SUBTITLE = '65 plantillas de pirograbado sombreadas con una guía paso a paso para cada diseño'
TAGLINE = 'Guía para principiantes · Páginas de práctica · De fácil a avanzado · Diseños extra gratis para imprimir'

LEVELS = {'Easy': 'Fácil', 'Medium': 'Intermedio', 'Advanced': 'Avanzado'}

LEVEL_INFO = {'Easy': {'time': '1 a 2 horas',
          'size': '15 a 20 cm',
          'intro': 'Contornos claros y sombreado sencillo. Empieza aquí, aunque ya hayas pirograbado antes: '
                   'estas plantillas son la mejor manera de aprender cómo se comporta tu pirógrafo.'},
 'Medium': {'time': '2 a 4 horas',
            'size': '20 a 25 cm',
            'intro': 'Más textura y más tonos. Usarás trazos tirados, rayado y punteado juntos en una misma '
                     'pieza.'},
 'Advanced': {'time': '4 a 8 horas o más',
              'size': '25 a 30 cm',
              'intro': 'Mucho detalle y toda la gama de tonos, del blanco al marrón oscuro. Tómate tu tiempo '
                       'y trabaja en varias sesiones.'}}

KINDS = {'fur': {'nibs': 'Punta de escritura (bola), punta de sombrear, punta de cuchillo pequeña',
         'tech': 'Trazos tirados, capas, sombreado suave',
         'steps': ['Transfiere el contorno, los ojos, la nariz y algunas líneas que indiquen hacia dónde '
                   'crece el pelo.',
                   'Pirograba primero los ojos y la nariz con la punta de escritura a calor medio. Deja en '
                   'cada ojo un puntito de madera sin tocar como brillo.',
                   'Pirograba el pelo con trazos tirados cortos en la dirección en que crece. Empieza por '
                   'las zonas más oscuras (alrededor de los ojos, bajo la barbilla, dentro de las orejas) y '
                   'tira hacia fuera.',
                   'Oscurece las sombras añadiendo más capas de trazos, no subiendo el calor.',
                   'Termina con una pasada suave de la punta de sombrear sobre el lado en sombra para unirlo '
                   'todo.']},
 'feathers': {'nibs': 'Punta de escritura (bola), punta de cuchillo, punta de sombrear',
              'tech': 'Filas de plumas, líneas finas, sombreado en capas',
              'steps': ['Transfiere el contorno, el ojo, el pico y los bordes de los grupos de plumas '
                        'principales.',
                        'Pirograba primero el ojo y el pico. Deja un brillo de madera sin tocar en el ojo.',
                        'Trabaja una fila de plumas cada vez. Cada pluma es más oscura en su base, donde se '
                        'mete bajo la siguiente.',
                        'Añade las barbas finas con la punta de cuchillo, en ángulo desde el centro de cada '
                        'pluma grande.',
                        'Oscurece las sombras donde las alas se unen al cuerpo y bajo la cabeza con algunas '
                        'capas más.']},
 'wings': {'nibs': 'Punta de escritura (bola), punta de sombrear',
           'tech': 'Contornos, venas finas, punteado',
           'steps': ['Transfiere el cuerpo, los bordes de las alas y las venas principales.',
                     'Pirograba los contornos con una línea media y constante. Las venas, más finas y '
                     'claras.',
                     'Pirograba la misma parte en las dos alas una detrás de otra (girando la tabla), para '
                     'que los dos lados coincidan.',
                     'Rellena los dibujos de las alas con punteado o sombreado suave. Deja zonas grandes sin '
                     'tocar para dar contraste.',
                     'Pirograba el cuerpo al final, con pequeños círculos o trazos cortos para una textura '
                     'aterciopelada.']},
 'flower': {'nibs': 'Punta de escritura (bola), punta de sombrear',
            'tech': 'Sombreado de pétalos, degradados, trabajo de línea',
            'steps': ['Transfiere los contornos de los pétalos, las hojas y el tallo.',
                      'Pirograba todos los contornos con una línea suave y uniforme.',
                      'Sombrea cada pétalo más oscuro en su base y donde se mete bajo otro pétalo, aclarando '
                      'hacia el borde.',
                      'Deja un borde fino sin tocar en los bordes curvados de los pétalos. Así parecen '
                      'recibir la luz.',
                      'Añade las venas de las hojas al final con trazos rápidos y suaves desde la línea '
                      'central hacia fuera.']},
 'mandala': {'nibs': 'Punta de escritura (bola), punta de sombrear',
             'tech': 'Línea uniforme, punteado, sombreado repetido',
             'steps': ['Transfiere con cuidado. Marca el punto central y comprueba que los círculos son '
                       'redondos.',
                       'Pirograba primero todos los contornos con un mismo ajuste de calor, para que todas '
                       'las líneas tengan el mismo grosor.',
                       'Trabaja del centro hacia fuera y gira la tabla en cada sección. Mantén la mano en la '
                       'misma posición cómoda.',
                       'Sombrea las repeticiones un anillo cada vez, para que todas las de un anillo se vean '
                       'iguales.',
                       'Usa punteado para los fondos y guarda los tonos más oscuros solo para los huecos más '
                       'profundos.']},
 'scales': {'nibs': 'Punta de escritura (bola), punta de sombrear',
            'tech': 'Sombreado de escamas, contornos, degradados',
            'steps': ['Transfiere el contorno y las filas principales de escamas o placas.',
                      'Pirograba los contornos con una línea media.',
                      'Sombrea cada escama o placa más oscura en un borde y más clara en el centro. Usa '
                      'siempre el mismo lado.',
                      'Trabaja a lo largo del cuerpo por filas, para que la luz venga siempre de la misma '
                      'dirección.',
                      'Oscurece las zonas donde el cuerpo gira o pasa por debajo de algo.']},
 'scene': {'nibs': 'Punta de escritura (bola), punta de sombrear, punta de cuchillo',
           'tech': 'Profundidad, punteado, rayado, textura de corteza',
           'steps': ['Transfiere las formas principales: edificios, árboles, el horizonte y el camino o el '
                     'agua.',
                     'Pirograba primero lo que está más cerca, con las líneas más fuertes y el mayor '
                     'detalle.',
                     'Pirograba lo lejano más claro y con menos detalle. Es lo que da profundidad a una '
                     'escena.',
                     'Pirograba el cielo con un punteado suave y deja la luna, las estrellas y las ventanas '
                     'iluminadas sin tocar.',
                     'Usa trazos tirados verticales para la corteza y líneas horizontales con pequeños '
                     'huecos para el agua.']},
 'figure': {'nibs': 'Punta de escritura (bola), punta de sombrear',
            'tech': 'Pliegues de tela, sombreado suave, rayado',
            'steps': ['Transfiere el contorno de la figura, la cara y los pliegues principales.',
                      'Pirograba la cara muy suave. Una cara queda mejor con pocas líneas y un sombreado '
                      'suave.',
                      'Pirograba los pliegues con trazos largos que sigan la tela: oscuro en la parte honda '
                      'de cada pliegue, claro en la parte elevada.',
                      'Construye las zonas más oscuras poco a poco con varias capas suaves.',
                      'Termina el fondo al final, más claro que la figura.']},
 'object': {'nibs': 'Punta de escritura (bola), punta de sombrear, punta de cuchillo',
            'tech': 'Brillos, rayado cruzado, textura',
            'steps': ['Transfiere los contornos y marca dónde van los brillos con una X suave a lápiz (los '
                      'dejarás sin tocar).',
                      'Pirograba los contornos con una línea media.',
                      'Sombrea cada objeto desde su lado más oscuro hacia el brillo.',
                      'Usa rayado cruzado para las sombras más profundas y deja los brillos como madera sin '
                      'tocar.',
                      'Añade al final los pequeños detalles de textura (veta, cerdas, grietas).']},
 'nature': {'nibs': 'Punta de escritura (bola), punta de sombrear',
            'tech': 'Trazos de textura, punteado, sombreado',
            'steps': ['Transfiere las formas principales.',
                      'Pirograba los contornos con una línea suave y uniforme.',
                      'Sombrea las partes de abajo y las zonas que no miran a la luz.',
                      'Añade textura: líneas de corteza, puntos de musgo y toques de hierba.',
                      'Comprueba el equilibrio desde lejos y oscurece solo donde haga falta más '
                      'profundidad.']},
 'frame': {'nibs': 'Punta de escritura (bola), punta de sombrear, punta de caligrafía (opcional)',
           'tech': 'Línea ornamental, punteado, letras',
           'steps': ['Transfiere el marco. Escribe a lápiz tu nombre, una fecha o una frase en el centro y '
                     'revisa el espacio.',
                     'Pirograba primero los contornos del marco, girando la tabla según avanzas.',
                     'Sombrea el marco: más oscuro donde las volutas se meten por debajo, claro en las '
                     'partes elevadas.',
                     'Pirograba las letras al final con la punta de escritura a calor medio, despacio y de '
                     'forma uniforme.',
                     'Borra las líneas de lápiz cuando la madera se haya enfriado.']}}

TITLES = {'27cbe356': 'Águila pescadora en una rama',
 '86828dcc': 'Ardilla con bellota',
 'd10bf0aa': 'Cabaña nevada',
 'f09e33b6': 'Colibrí y campanilla',
 '0c14dec0': 'Monarca sobre algodoncillo',
 '8a4b42d0': 'Mandala de nudo de loto',
 'a7c2c4e1': 'Perro fiel',
 '2690b217': 'Ciervo de cola blanca',
 'b9c4ac84': 'Mariposa con rayos de sol',
 '3f754877': 'Tortuga verde',
 'fef879c6': 'Velero',
 '05a79c53': 'Sendero del bosque',
 '80640ccf': 'Bisonte americano',
 'ef999a47': 'Espíritu del árbol',
 '493958de': 'Sirena',
 'a1036ca0': 'Libélula estrellada',
 '0a110fc7': 'Liebre americana',
 '45004706': 'Puercoespín en un tronco',
 '5abb9349': 'Cara de zorro',
 '6ba6ccf2': 'Cardenal en el cornejo',
 '1b147579': 'Mapache en un tocón',
 '5a15a3d6': 'Mandala de sol y luna',
 'e96ccc9e': 'Lobo en la roca',
 '4a0450b7': 'Pato joyuyo en el estanque',
 'e5dae120': 'Abeja',
 'cfe78d65': 'Sombrero y escoba',
 '2fc9c24e': 'Búho con halo',
 '06883a5b': 'Botellas antiguas',
 '0d511ec7': 'Rostro de loto',
 'f86c21f2': 'Oso de la luna',
 '5ff64a7c': 'Sol sonriente',
 '198420ca': 'Marco redondo',
 'a7426923': 'Espadachín encapuchado',
 '14839fc9': 'Mandala de estrella',
 '81ca6074': 'Retrato de águila',
 'ae932cf6': 'Fantasma del bosque',
 '9b8ce79e': 'Pulpo',
 '15582970': 'Nudo de cadena',
 'ed40b9b2': 'Daga y estrella',
 '3b43ab01': 'Gato con estrellas',
 'd2b16b58': 'Girasol con cara de sol',
 '4eab0edc': 'Marco ornamental para nombre',
 '3a90b1c0': 'Unicornio alado',
 '69508c4b': 'Pueblo a la luz de la luna',
 'fe38832c': 'Dragón enroscado',
 'e9e58f37': 'Mandala de luna y estrellas',
 '511f123d': 'Mariposa entre flores',
 '94c23c63': 'Cabaña en el bosque',
 '104cd291': 'Medallón de tulipán',
 '2e0a30c6': 'Ojo de dragón',
 'fea850e1': 'Viajero enmascarado',
 '2fb5fd27': 'Árbol de la vida',
 '3b9b4b80': 'Búho en vuelo',
 '003d8f90': 'Pueblo bajo las estrellas',
 '9876608e': 'Íbice saltando',
 '77befcd9': 'Grizzly en una roca del río',
 '2cb6b186': 'Gato atigrado con rayos de sol',
 '50c7c7c1': 'Árbol a la luz de la luna',
 '82717b4a': 'Retrato de oso',
 '1d2a057f': 'Mariposa con flores',
 'd9f5a6ca': 'Mariposa tribal',
 '9b80fd97': 'León rugiendo',
 '64d7d37c': 'León majestuoso',
 'd02ed807': 'Águila con flores',
 '3152be88': 'Dragón tribal',
 'aa9f493e': 'Mariposa luna',
 '1fcaeda8': 'Setas',
 '6353674d': 'Colibrí y flores de trompeta',
 '5ea5ccad': 'Mariposa sencilla',
 'ac8b9bed': 'Tortuga marina',
 'd82a41a6': 'Cabeza de caballo',
 '3a373537': 'Conejo entre flores silvestres',
 'b03a3998': 'Pequeño erizo',
 'c69e11d9': 'Rosa clásica',
 '6386a97c': 'Girasol',
 '9892638d': 'Tulipán con rayos de sol',
 '75314e80': 'Libélula',
 '4ac7b4d3': 'Aligátor americano',
 'c9c31de3': 'Petirrojo americano',
 '3bbe6ac6': 'Armadillo en un sendero de arena',
 'b35292df': 'Frailecillo atlántico',
 '251d9123': 'Tejón',
 'a68e173c': 'Águila calva en una rama de pino',
 '8154fb04': 'Castor junto al estanque',
 '0513411d': 'Martín pescador norteamericano',
 '1f1de242': 'Beluga',
 'c053d54d': 'Carnero de las Rocosas',
 '4f65d503': 'Hurón de patas negras',
 '0d36cca2': 'Arrendajo azul y bellotas',
 'aa14942c': 'Lince rojo en una roca',
 'dcbb2b9a': 'Uapití macho',
 '614b3066': 'Alce macho en la marisma',
 'fd4cfd40': 'Barnacla canadiense',
 '25568dde': 'Caribú en la tundra',
 '5003f2cd': 'Ampelis americano',
 '7ea7f3f1': 'Ardilla listada',
 'c1c2a373': 'Pecarí de collar',
 'e93239f6': 'Colimbo grande',
 '1e51cf02': 'Coyote en una cresta',
 '46b881d5': 'Tortuga de caja',
 '3404a3cd': 'Monstruo de Gila',
 '2aabae1d': 'Águila real',
 '72bbf20c': 'Lobo gris',
 '7e230886': 'Búho real americano',
 '273d5201': 'Marmota',
 '3e95b5f4': 'Foca común',
 '7e748874': 'Halcón en una cornisa',
 '84443e10': 'Garza en la marisma',
 '8d282059': 'Ballena jorobada',
 '9fdf3035': 'Ánade real',
 '22f9b2d6': 'Manatí',
 '24b6a0c2': 'Visón',
 'f9026099': 'Cabra de las Rocosas',
 '256da443': 'Puma descansando',
 '28f7ef30': 'Buey almizclero',
 '13f4aff5': 'Zarigüeya en una rama',
 'd083078b': 'Orca saltando',
 'eedd3f12': 'Pelícano en un poste',
 '9201f78e': 'Halcón peregrino',
 '05137da9': 'Pika con flores silvestres',
 '92d03813': 'Picamaderos crestado',
 '06f39a46': 'Marta americana',
 '588e9338': 'Oso polar',
 'd468229c': 'Perrito de las praderas',
 '7c9961f6': 'Berrendo',
 '689e5bd0': 'Serpiente de cascabel',
 'f991b473': 'Zorro rojo',
 '29c624a9': 'Cacomixtle',
 '2bd11948': 'Nutria de río',
 '91b4ac36': 'Correcaminos',
 'b25dda5b': 'Grulla canadiense',
 '94a694ce': 'Salamandra moteada',
 'd04ecf63': 'Mofeta rayada',
 '60c7d771': 'Morsa en el hielo',
 'cbdbaf67': 'Ciervo de cola blanca macho',
 '74ab364b': 'Pavo salvaje',
 '2f53e6e0': 'Glotón'}

TIPS = {'27cbe356': 'El ala oscura y la franja del ojo sostienen este diseño. Constrúyelas en tres pasadas suaves '
             'en lugar de una caliente para que los bordes de las plumas queden nítidos.',
 '86828dcc': 'Tira el pelo de la cola hacia fuera desde el centro de la cola en curvas largas. Deja claro el '
             'borde de la cola para que parezca esponjosa.',
 'd10bf0aa': 'La nieve es madera sin tocar. Sombrea solo las sombras sobre la nieve, bajo los árboles y el '
             'tejado de la cabaña, con un punteado suave.',
 'f09e33b6': 'Deja las alas claras, pirograbando solo las líneas de las plumas. La garganta y el lomo más '
             'oscuros hacen que las alas parezcan en movimiento.',
 '0c14dec0': 'Pirograba primero las venas oscuras de las alas y deja claras las celdas entre ellas. Los '
             'puntos blancos del borde del ala quedan como madera sin tocar.',
 '8a4b42d0': 'Marca el centro con un punto a lápiz y pirograba una sección; luego gira la tabla y repite. '
             'Todas las secciones coincidirán.',
 'a7c2c4e1': 'Mira una foto de tu propio perro. Añadir un pequeño detalle, como una chapa con su nombre en '
             'el collar, lo convierte en un regalo.',
 '2690b217': 'Pirograba primero las astas, mientras tienes la mano descansada. Sombrea solo un lado de cada '
             'punta para que parezcan redondas.',
 'b9c4ac84': 'Pirograba primero la mariposa y luego los rayos. Detén los rayos un poco antes de que toquen '
             'las alas para que la mariposa se vea limpia.',
 '3f754877': 'Oscurece cada placa del caparazón hacia sus bordes y deja el centro más claro. Ese truco hace '
             'que el caparazón parezca redondeado.',
 'fef879c6': 'Pirograba las velas muy suaves, con un sombreado ligero en un lado. Guarda los tonos oscuros '
             'para el casco y las olas de debajo.',
 '05a79c53': 'Los árboles del fondo deben ser más claros y con menos detalle que los de delante. Así se crea '
             'la sensación de profundidad.',
 '80640ccf': 'Usa pequeños círculos apretados en la cabeza y la joroba, y trazos más largos y claros en la '
             'mitad trasera. El contraste resalta el pelaje lanudo.',
 'ef999a47': 'Usa trazos largos como de corteza para la barba y un sombreado más oscuro en las grietas '
             'profundas para que la cara parezca tallada.',
 '493958de': 'Pirograba el pelo con trazos largos en forma de S. Sombrea las escamas de la cola fila a fila, '
             'más oscuras en el borde inferior de cada escama.',
 'a1036ca0': 'Deja las estrellas pequeñas como madera sin tocar y puntea el fondo a su alrededor. No '
             'pirograbes las estrellas.',
 '0a110fc7': 'Esta liebre es casi blanca, así que mantén el sombreado suave. Lo más oscuro: el ojo, las '
             'puntas de las orejas y la sombra bajo el cuerpo.',
 '45004706': 'Tira cada púa desde el cuerpo hacia fuera y levanta en la punta. Haz capas: más oscuras en la '
             'base, más claras hacia las puntas.',
 '5abb9349': 'El pelo blanco de las mejillas y del pecho debe quedar casi sin tocar. Oscurece solo la zona '
             'justo alrededor para que brillen.',
 '6ba6ccf2': 'La máscara negra de la cara es el punto más oscuro de la página. Pirográbala al final, después '
             'del resto del pájaro, para juzgar lo oscura que debe ser.',
 '1b147579': 'Ve despacio con el antifaz alrededor de los ojos. Deja un anillo fino y claro alrededor de '
             'cada ojo para que siga brillando dentro del antifaz oscuro.',
 '5a15a3d6': 'Pirograba la luna un poco más clara que el sol que la rodea, para que la luna sea el centro de '
             'atención.',
 'e96ccc9e': 'Pirograba la roca con un rayado cruzado áspero y el lobo con trazos tirados suaves; el '
             'contraste hace que el lobo destaque.',
 '4a0450b7': 'Cada mancha de color se convierte en un tono distinto. Planea 4 tonos antes de empezar: '
             'franjas blancas, pecho claro, lomo medio, cabeza oscura.',
 'e5dae120': 'Usa pequeños círculos para el cuerpo peludo y líneas muy finas y claras para las venas de las '
             'alas.',
 'cfe78d65': 'Pirograba las cerdas de la escoba con trazos largos y rápidos desde la atadura hacia fuera, '
             'más oscuros cerca de la atadura.',
 '2fc9c24e': 'Mantén el halo claro y uniforme. Un anillo de punteado fino se ve más suave que una línea '
             'oscura continua.',
 '06883a5b': 'El vidrio son brillos: deja franjas largas y claras sin pirograbar en cada botella y oscurece '
             'los bordes.',
 '0d511ec7': 'Mantén la cara muy clara, solo con un sombreado suave. Pon más detalle y más oscuridad en los '
             'pétalos de alrededor.',
 'f86c21f2': 'Pirograba la luna creciente de la frente muy suave, para que se vea como una marca y no como '
             'un agujero.',
 '5ff64a7c': 'Sombrea los rayos desde la cara hacia fuera y deja la cara más clara para que la sonrisa se '
             'lea fácilmente.',
 '198420ca': 'Pirograba una frase corta, una fecha de boda o el nombre de una mascota en el centro. Centra '
             'el texto doblando por la mitad una copia en papel.',
 'a7426923': 'Pirograba las volutas de humo con muy poco calor y trazos rápidos para que se vean suaves y en '
             'movimiento.',
 '14839fc9': 'Usa el mismo ajuste de calor en cada repetición. Apúntalo en tus notas para poder volver a él.',
 '81ca6074': 'Cada pluma es más oscura en su base, donde se mete bajo la siguiente. Trabaja por filas desde '
             'el pico hacia el pecho.',
 'ae932cf6': 'La túnica de la figura es más oscura en el centro y se funde con los árboles. Constrúyela poco '
             'a poco con muchas capas suaves.',
 '9b8ce79e': 'Sombrea bajo cada tentáculo donde se enrosca y deja las ventosas como círculos claros con un '
             'borde oscuro en un lado.',
 '15582970': 'Cada eslabón pasa por encima y por debajo del siguiente. Oscurece el eslabón de abajo justo '
             'donde desaparece.',
 'ed40b9b2': 'Deja sin pirograbar una línea fina y clara a lo largo de la hoja. Ese reflejo la hace parecer '
             'de metal.',
 '3b43ab01': 'Deja un puntito sin pirograbar en cada ojo como reflejo de luz. Da vida al gato.',
 'd2b16b58': 'Sombrea cada pétalo más oscuro en su base, donde se une con la cara, y más claro en la punta.',
 '4eab0edc': 'El centro libre está pensado para un nombre, una fecha o una inicial familiar. Escribe primero '
             'las letras a lápiz y luego pirográbalas con la punta de escritura.',
 '3a90b1c0': 'Pirograba las plumas de las alas por filas, más oscuras donde cada fila se mete bajo la de '
             'arriba.',
 '69508c4b': 'Pirograba el cielo con un punteado suave y uniforme y deja la luna y las estrellas sin tocar. '
             'Mantén las paredes de las casas más claras que los tejados.',
 'fe38832c': 'Trabaja las escamas por filas a lo largo del cuerpo. Cada escama lleva un borde oscuro en el '
             'lado contrario a la luz.',
 'e9e58f37': 'Pirograba primero todos los contornos con un mismo ajuste de calor y luego sombrea anillo a '
             'anillo desde el centro hacia fuera.',
 '511f123d': 'Muchas flores superpuestas: sombrea donde un pétalo pasa por debajo de otro. Eso es lo que '
             'crea profundidad.',
 '94c23c63': 'Deja las ventanas sin tocar y puntea suavemente a su alrededor. Parecerá que la cabaña tiene '
             'una luz cálida dentro.',
 '104cd291': 'Pirograba primero el borde redondo y luego el tulipán. Girar la tabla según avanzas mantiene '
             'el círculo suave.',
 '2e0a30c6': 'Empieza por la pupila y el ojo, y luego construye las escamas hacia fuera. Deja un brillo '
             'claro sin pirograbar en el globo ocular.',
 'fea850e1': 'Pliegues de tela: pirograba oscuro en la parte honda de cada pliegue y deja clara la parte '
             'elevada. Sigue el pliegue con trazos largos.',
 '2fb5fd27': 'Las ramas y las raíces se reflejan entre sí. Pirograba una rama y luego su raíz '
             'correspondiente para que los dos lados queden equilibrados.',
 '3b9b4b80': 'Pirograba cada pluma larga del ala con un solo trazo constante. Los trazos cortos y '
             'entrecortados se ven desordenados en las plumas grandes.',
 '003d8f90': 'El cielo en remolinos requiere paciencia: pirograba los remolinos con trazos largos y curvos, '
             'todos en la misma dirección.',
 '9876608e': 'Mantén claras las estrellas alrededor del íbice. Un animal oscuro sobre un fondo claro muestra '
             'mejor el movimiento.',
 '77befcd9': 'Usa primero la punta de sombrear para las sombras grandes y luego añade encima trazos de pelo '
             'con la punta de escritura. Mantén la cara más clara que el cuerpo.',
 '2cb6b186': 'Pirograba las rayas atigradas con trazos tirados en la dirección del pelo, nunca como formas '
             'planas rellenas.',
 '50c7c7c1': 'Deja la luna llena como madera sin tocar. Un anillo suave de punteado a su alrededor la hace '
             'brillar.',
 '82717b4a': 'El pelo del oso es espeso: usa trazos tirados más largos que se superpongan y construye las '
             'zonas oscuras en tres o cuatro capas suaves.',
 '1d2a057f': 'Mantén las flores más claras que la mariposa para que quede claro que ella es la protagonista.',
 'd9f5a6ca': 'Las formas atrevidas como estas quedan mejor con un sombreado suave y uniforme. Usa la punta '
             'de sombrear a poco calor y rellena despacio en pequeños círculos.',
 '9b80fd97': 'Sombrea la boca abierta por capas. Deja los dientes como madera sin tocar con un contorno fino '
             'y oscuro para el mayor contraste.',
 '64d7d37c': 'La melena está hecha de muchos rizos. Pirograba cada rizo más oscuro en el interior de la '
             'curva y deja que se aclare hacia la punta.',
 'd02ed807': 'Sombrea las flores con suavidad y guarda los tonos más oscuros para el ojo del águila y el '
             'borde del pico.',
 '3152be88': 'Pirograba el contorno a velocidad constante para que el grosor de la línea no cambie nunca. '
             'Luego rellena las formas con un sombreado suave y plano.'}

STRINGS = {
    'Copyright and use':
        'Derechos de autor y uso',
    '<b>{0}</b>':
        '<b>{0}</b>',
    'Copyright © {0}{1}. All rights reserved.':
        'Copyright © {0}{1}. Todos los derechos reservados.',
    'You may trace, transfer and burn the patterns in this book for personal projects and for gifts, and you may sell items you burned yourself by hand. You may not copy, share, sell or give away the patterns or the digital files, in print or digital form.':
        'Puedes calcar, transferir y pirograbar las plantillas de este libro para proyectos personales y para regalos, y puedes vender las piezas que hayas pirograbado tú mismo a mano. No puedes copiar, compartir, vender ni regalar las plantillas ni los archivos digitales, ni en papel ni en formato digital.',
    '<b>Safety notice.</b> Wood burning uses tools that get extremely hot and produces smoke. Always follow the instructions that came with your tool, work in a ventilated area and keep tools away from children. The author is not responsible for any injury or damage that results from the use of the information in this book.':
        '<b>Aviso de seguridad.</b> La pirografía usa herramientas que se calientan muchísimo y produce humo. Sigue siempre las instrucciones de tu aparato, trabaja en un lugar ventilado y mantén las herramientas fuera del alcance de los niños. El autor no se hace responsable de lesiones o daños derivados del uso de la información de este libro.',
    'Digital version + {0} bonus designs':
        'Versión digital + {0} diseños extra',
    'Every pattern in this book is also available as a <b>printable PDF</b>, plus {0} bonus designs that are not printed in this book. Print a pattern at any size, as many times as you like, and keep this book whole. <b>The download codes are on the last page of this book (page {1}).</b>':
        'Todas las plantillas de este libro están también disponibles en <b>PDF para imprimir</b>, más {0} diseños extra que no están impresos en este libro. Imprime una plantilla al tamaño que quieras, tantas veces como quieras, y conserva el libro entero. <b>Los códigos de descarga están en la última página de este libro (página {1}).</b>',
    'Printing tips':
        'Consejos de impresión',
    'Print on plain paper at 100% ("actual size") for the size shown in the book. To fit a smaller or larger board, use the scale setting of your printer or a copy shop: 80% for a smaller piece, 120 to 150% for a bigger one. Measure your board first, then choose the size.':
        'Imprime en papel normal al 100% («tamaño real») para obtener la medida que indica el libro. Para una tabla más pequeña o más grande, usa la escala de tu impresora o de una copistería: 80% para una pieza más pequeña, del 120 al 150% para una más grande. Mide primero la tabla y luego elige el tamaño.',
    'Contents':
        'Índice',
    'How to use this book':
        'Cómo usar este libro',
    'Part 1: Beginner guide':
        'Parte 1: Guía para principiantes',
    'What you need':
        'Lo que necesitas',
    'Safety first':
        'Lo primero, la seguridad',
    'Choosing your wood':
        'Elegir la madera',
    'Preparing the surface':
        'Preparar la superficie',
    'Transferring a pattern':
        'Transferir una plantilla',
    'Heat, speed and pressure':
        'Calor, velocidad y presión',
    'Six techniques to master':
        'Seis técnicas que dominar',
    'Building tone: light to dark':
        'Crear tonos: de claro a oscuro',
    'Your first burn, step by step':
        'Tu primer pirograbado, paso a paso',
    'Fixing mistakes':
        'Corregir errores',
    'Finishing and sealing':
        'Acabado y sellado',
    'Part 2: Practice pages':
        'Parte 2: Páginas de práctica',
    'Part 3: The patterns':
        'Parte 3: Las plantillas',
    'Patterns 1 to {0}, each with its Burn Guide':
        'Plantillas de la 1 a la {0}, cada una con su guía',
    'This book is made for people who have never held a wood burning pen, and for those who want to get better. It has three parts:':
        'Este libro está hecho para quien nunca ha sostenido un pirógrafo y para quien quiere mejorar. Tiene tres partes:',
    '<b>Part 1, the beginner guide</b>, explains tools, wood, safety, transferring and the six techniques you need. Read it once before you start; come back to it any time.':
        '<b>Parte 1, la guía para principiantes</b>, explica las herramientas, la madera, la seguridad, la transferencia y las seis técnicas que necesitas. Léela una vez antes de empezar y vuelve a ella cuando quieras.',
    '<b>Part 2, practice pages</b>, are drills you transfer to scrap wood to learn control and tone.':
        '<b>Parte 2, las páginas de práctica</b>, son ejercicios que transfieres a madera de prueba para aprender control y tono.',
    '<b>Part 3, {0} patterns</b>, each marked Easy, Medium or Advanced with dots. Every pattern has its own <b>Burn Guide</b> on the facing page: time, wood size, which tips to use, step-by-step instructions, a pro tip, and space for your own notes and heat settings.':
        '<b>Parte 3, {0} plantillas</b>, cada una marcada con puntos como Fácil, Intermedio o Avanzado. Cada plantilla tiene su propia <b>guía de pirograbado</b> en la página de enfrente: tiempo, tamaño de la madera, qué puntas usar, instrucciones paso a paso, un consejo profesional y espacio para tus notas y ajustes de calor.',
    '<b>Difficulty</b>':
        '<b>Dificultad</b>',
    '<b>{0}</b>: {1}':
        '<b>{0}</b>: {1}',
    '<b>About the shading in the patterns</b>':
        '<b>Sobre el sombreado de las plantillas</b>',
    'The patterns are drawn the way they will be burned: dots (stippling), lines (hatching) and short strokes. You do not need to transfer every dot. Transfer the outlines and the main shadow edges, then keep the book open next to your board and copy the shading by eye.':
        'Las plantillas están dibujadas tal como se van a pirograbar: puntos (punteado), líneas (rayado) y trazos cortos. No hace falta transferir cada punto. Transfiere los contornos y los bordes de las sombras principales, y después deja el libro abierto junto a la tabla y copia el sombreado a ojo.',
    'Start here':
        'Empieza aquí',
    'Burn two or three Easy patterns before you try a Medium one, even if you have some experience. Every pen, tip and piece of wood behaves a little differently, and easy patterns teach you how yours behaves.':
        'Pirograba dos o tres plantillas fáciles antes de probar una intermedia, aunque tengas algo de experiencia. Cada pirógrafo, punta y trozo de madera se comporta de forma un poco distinta, y las plantillas fáciles te enseñan cómo se comporta el tuyo.',
    'Part 1 · Beginner guide':
        'Parte 1 · Guía para principiantes',
    '<b>The burner</b>':
        '<b>El pirógrafo</b>',
    'Type':
        'Tipo',
    'What it is':
        'Qué es',
    'Good for':
        'Ideal para',
    'Solid-point pen':
        'Pirógrafo de punta sólida',
    'Looks like a soldering iron. Screw-in brass tips. Often one fixed heat or a simple dial.':
        'Parece un soldador. Puntas de latón que se enroscan. A menudo un solo calor fijo o un regulador sencillo.',
    'Low-cost start, bold lines, lettering, gourds.':
        'Empezar con poco dinero, líneas gruesas, letras, calabazas.',
    'Wire-nib burner':
        'Pirógrafo de punta de hilo',
    'A control box with a heat dial and light pens with thin wire tips. Heats and cools in seconds.':
        'Una caja de control con regulador de calor y lápices ligeros con puntas finas de hilo. Se calienta y se enfría en segundos.',
    'Fine detail, shading, everything in this book. Recommended.':
        'Detalles finos, sombreado, todo lo de este libro. Recomendado.',
    '<b>The tips you will use most</b>':
        '<b>Las puntas que más usarás</b>',
    'Tip':
        'Punta',
    'Shape':
        'Forma',
    'Use it for':
        'Úsala para',
    'Writing / ball tip':
        'Punta de escritura / de bola',
    'A small round ball or loop':
        'Una pequeña bola o lazo redondo',
    'Outlines, lettering, stippling, smooth curves in any direction.':
        'Contornos, letras, punteado, curvas suaves en cualquier dirección.',
    'Shading tip':
        'Punta de sombrear',
    'A flat spoon or paddle':
        'Una cuchara o paleta plana',
    'Soft, even tone over larger areas.':
        'Tonos suaves y uniformes en zonas grandes.',
    'Skew / knife tip':
        'Punta de cuchillo / sesgada',
    'A thin angled blade':
        'Una hoja fina en ángulo',
    'Crisp straight lines, fur and feather strokes, fine detail.':
        'Líneas rectas nítidas, trazos de pelo y plumas, detalles finos.',
    'Universal tip':
        'Punta universal',
    'A wedge (solid-point pens)':
        'Una cuña (pirógrafos de punta sólida)',
    'Lines with the edge, shading with the flat side.':
        'Líneas con el canto, sombreado con la parte plana.',
    '<b>Other supplies</b>':
        '<b>Otros materiales</b>',
    'Wood: basswood rounds or boards (see page %d).':
        'Madera: rodajas o tablas de tilo (ver página %d).',
    'Sandpaper in 220 and 320 or 400 grit, and a soft brush or cloth for dust.':
        'Papel de lija de grano 220 y 320 o 400, y un pincel suave o un paño para el polvo.',
    "Graphite transfer paper (not carbon paper), a pencil, painter's tape and a ballpoint pen.":
        'Papel de transferencia de grafito (no papel carbón), un lápiz, cinta de carrocero y un bolígrafo.',
    'A kneaded or white eraser to remove pencil lines after burning.':
        'Una goma moldeable o blanca para borrar las líneas de lápiz después de pirograbar.',
    'Needle-nose pliers to change hot tips, and a small fan or open window for ventilation.':
        'Alicates de punta fina para cambiar las puntas calientes, y un ventilador pequeño o una ventana abierta para ventilar.',
    'Fine sandpaper (600 grit or finer) or a leather strop to keep tips clean.':
        'Lija fina (grano 600 o más) o un asentador de cuero para mantener las puntas limpias.',
    'A wood burning tip reaches several hundred degrees. A few simple habits keep you safe:':
        'Una punta de pirógrafo alcanza varios cientos de grados. Unos hábitos sencillos te mantienen a salvo:',
    '<b>Always use the stand.</b> Put the pen in its stand every time you stop, even for a second.':
        '<b>Usa siempre el soporte.</b> Pon el lápiz en su soporte cada vez que pares, aunque sea un segundo.',
    '<b>Ventilate.</b> Work near an open window or let a small fan blow the smoke away from your face, not toward it. Take breaks.':
        '<b>Ventila.</b> Trabaja cerca de una ventana abierta o deja que un ventilador pequeño aleje el humo de tu cara, no hacia ella. Haz pausas.',
    '<b>Burn only natural wood.</b> Never burn painted, varnished, pressure-treated wood, MDF, particleboard or plastic. They give off harmful fumes.':
        '<b>Pirograba solo madera natural.</b> Nunca pirograbes madera pintada, barnizada o tratada a presión, MDF, aglomerado ni plástico. Desprenden humos nocivos.',
    '<b>Change tips safely.</b> Turn the unit off and use pliers. Tips stay hot for a while.':
        '<b>Cambia las puntas con seguridad.</b> Apaga el aparato y usa alicates. Las puntas siguen calientes un rato.',
    '<b>Protect your table.</b> Work on a heat-resistant surface and keep paper and cloth away from the stand.':
        '<b>Protege tu mesa.</b> Trabaja sobre una superficie resistente al calor y mantén papeles y telas lejos del soporte.',
    '<b>Unplug when done</b> and store the burner out of reach of children and pets.':
        '<b>Desenchufa al terminar</b> y guarda el pirógrafo fuera del alcance de niños y mascotas.',
    '<b>Watch your hand.</b> Hold the pen by the grip, not near the tip. Some pens get warm with long use: rest and let it cool.':
        '<b>Cuidado con la mano.</b> Sujeta el lápiz por la empuñadura, no cerca de la punta. Algunos lápices se calientan con el uso prolongado: descansa y deja que se enfríe.',
    'Comfort tip':
        'Consejo de comodidad',
    'Rest your hand on a folded paper towel while you work. It keeps sweat and skin oils off the wood, which can cause blotchy burning, and it protects your finished areas.':
        'Apoya la mano en una servilleta de papel doblada mientras trabajas. Evita que el sudor y la grasa de la piel lleguen a la madera, lo que puede causar manchas al pirograbar, y protege las zonas terminadas.',
    '<b>Before every session</b>':
        '<b>Antes de cada sesión</b>',
    'Window open or fan on':
        'Ventana abierta o ventilador encendido',
    'Stand in place, cord out of the way':
        'Soporte en su sitio, cable apartado',
    'Pliers and a cleaned tip ready':
        'Alicates y una punta limpia a mano',
    'Scrap wood ready for a test burn':
        'Madera de prueba lista para probar',
    'Tea or water out of elbow reach':
        'Té o agua lejos del codo',
    'The right wood makes burning easy. Look for wood that is light in color, smooth, with fine and even grain.':
        'La madera adecuada facilita mucho el pirograbado. Busca madera de color claro, lisa y con veta fina y uniforme.',
    'Wood':
        'Madera',
    'How it burns':
        'Cómo se pirograba',
    'Rating for beginners':
        'Valoración para principiantes',
    'Basswood (linden)':
        'Tilo',
    'Soft, pale, very even grain. Burns smooth and predictable. Rounds with bark are easy to find.':
        'Blanda, clara, veta muy uniforme. Se pirograba de forma suave y previsible. Las rodajas con corteza son fáciles de encontrar.',
    '5 of 5: best choice':
        '5 de 5: la mejor opción',
    'Birch plywood':
        'Contrachapado de abedul',
    'Pale and smooth, cheap, good for practice. The thin top layer can burn through if you press hard.':
        'Claro y liso, barato, bueno para practicar. La fina capa superior puede quemarse del todo si aprietas mucho.',
    '4 of 5: great for practice':
        '4 de 5: ideal para practicar',
    'Poplar':
        'Álamo',
    'Light and fairly even, but may have green or grey streaks.':
        'Claro y bastante uniforme, pero puede tener vetas verdes o grises.',
    '3 of 5: good':
        '3 de 5: bueno',
    'Maple':
        'Arce',
    'Hard and very pale. Needs more heat and patience, gives crisp detail.':
        'Duro y muy claro. Necesita más calor y paciencia, da detalles nítidos.',
    '3 of 5: for later':
        '3 de 5: para más adelante',
    'Pine':
        'Pino',
    'Soft and hard rings side by side and sticky resin. Lines wander and smoke.':
        'Anillos blandos y duros uno al lado del otro y resina pegajosa. Las líneas se desvían y echa humo.',
    '1 of 5: avoid at first':
        '1 de 5: evítalo al principio',
    'Oak, ash':
        'Roble, fresno',
    'Open grain with deep pores. Fine lines skip.':
        'Veta abierta con poros profundos. Las líneas finas saltan.',
    '<b>Other surfaces you can burn</b>':
        '<b>Otras superficies que puedes pirograbar</b>',
    'Cork coasters, natural leather (vegetable-tanned only), dried gourds, unfinished wooden spoons and cutting boards (burn on the back, not the cutting side), and thick watercolor paper.':
        'Posavasos de corcho, cuero natural (solo curtido vegetal), calabazas secas, cucharas y tablas de cortar de madera sin tratar (pirograba la parte de atrás, no la de cortar) y papel de acuarela grueso.',
    'Choosing a board':
        'Elegir una tabla',
    "Hold the board flat to a window and look across it. Pick one without dark streaks, cracks or knots in the area where your design will go. Check the size you need on each pattern's Burn Guide.":
        'Sujeta la tabla plana frente a una ventana y mírala de lado. Elige una sin vetas oscuras, grietas ni nudos en la zona donde irá el diseño. Consulta el tamaño que necesitas en la guía de cada plantilla.',
    '<b>Where to find wood</b>':
        '<b>Dónde encontrar madera</b>',
    'Craft stores and online shops sell basswood rounds ("live edge" slices with bark) and smooth basswood boards in many sizes. Hardware stores sell birch plywood: ask for a cabinet grade with a smooth face. Buy a few extra small pieces for testing.':
        'Las tiendas de manualidades y las tiendas en línea venden rodajas de tilo (con corteza) y tablas lisas de tilo de muchos tamaños. Las ferreterías venden contrachapado de abedul: pide uno de calidad para muebles con una cara lisa. Compra algunas piezas pequeñas de más para hacer pruebas.',
    'Smooth wood is the secret to clean lines. On rough wood the tip catches and skips.':
        'La madera lisa es el secreto de las líneas limpias. En madera áspera la punta se engancha y salta.',
    '<b>Sand with the grain</b> using 220 grit on a sanding block. Use light, even strokes.':
        '<b>Lija a favor de la veta</b> con grano 220 en un taco de lijar. Haz pasadas suaves y uniformes.',
    '<b>Finish with 320 or 400 grit</b> until the surface feels silky.':
        '<b>Termina con grano 320 o 400</b> hasta que la superficie esté sedosa.',
    '<b>Optional, for the smoothest surface:</b> wipe the board with a damp cloth, let it dry, and sand lightly again. This removes fibers that would stand up later.':
        '<b>Opcional, para la superficie más lisa:</b> pasa un paño húmedo por la tabla, deja que se seque y vuelve a lijar suavemente. Así eliminas las fibras que se levantarían más tarde.',
    '<b>Remove all dust</b> with a soft brush or a dry cloth.':
        '<b>Quita todo el polvo</b> con un pincel suave o un paño seco.',
    '<b>Check under side light.</b> Hold a lamp low to the side. Scratches and bumps cast shadows: sand them out now.':
        '<b>Revisa con luz lateral.</b> Coloca una lámpara baja a un lado. Los arañazos y bultos hacen sombra: líjalos ahora.',
    '<b>Test on the back.</b> Burn a few lines on the back or the edge to feel how this piece of wood reacts.':
        '<b>Prueba por detrás.</b> Pirograba unas líneas en la parte de atrás o en el canto para notar cómo reacciona esta madera.',
    'Plan the placement':
        'Planifica la colocación',
    'Lay a paper copy of the pattern on the board before transferring. Move it around until it sits well, away from knots and cracks, and with room for a hanging hole or a name if you want one.':
        'Pon una copia en papel de la plantilla sobre la tabla antes de transferir. Muévela hasta que quede bien, lejos de nudos y grietas, y con espacio para un agujero para colgar o un nombre si lo quieres.',
    '<b>Keep it clean</b>':
        '<b>Mantenla limpia</b>',
    'Wash your hands before you start, and avoid hand cream. Graphite smudges can be lifted with a kneaded eraser before burning; once burned over, they stay. Store prepared boards flat in a dry place.':
        'Lávate las manos antes de empezar y evita la crema de manos. Las manchas de grafito se pueden quitar con una goma moldeable antes de pirograbar; una vez pirograbadas encima, se quedan. Guarda las tablas preparadas en plano y en un lugar seco.',
    'You only need to transfer <b>outlines and the main shadow edges</b>. Shading is added by eye.':
        'Solo necesitas transferir <b>los contornos y los bordes de las sombras principales</b>. El sombreado se añade a ojo.',
    'tape: hinge on top':
        'cinta: bisagra arriba',
    'pattern (face up)':
        'plantilla (boca arriba)',
    'graphite paper':
        'papel de grafito',
    'wood (sanded)':
        'madera (lijada)',
    '<b>Method 1: graphite transfer paper</b> (easiest)':
        '<b>Método 1: papel de transferencia de grafito</b> (el más fácil)',
    'Tape the pattern to the board along the top edge only, so it works like a hinge.':
        'Pega la plantilla a la tabla solo por el borde de arriba, para que funcione como una bisagra.',
    'Slide graphite paper, dark side down, under the pattern.':
        'Desliza el papel de grafito, con la cara oscura hacia abajo, debajo de la plantilla.',
    'Trace the lines with a ballpoint pen and light pressure. Lift a corner now and then to check.':
        'Repasa las líneas con un bolígrafo y poca presión. Levanta una esquina de vez en cuando para comprobar.',
    '<b>Method 2: pencil rub-on</b> (no special paper)':
        '<b>Método 2: frotado con lápiz</b> (sin papel especial)',
    'Turn the printed pattern over and cover the back of the lines with a soft pencil (2B to 6B).':
        'Da la vuelta a la plantilla impresa y cubre el reverso de las líneas con un lápiz blando (de 2B a 6B).',
    'Tape it face up on the board and trace the lines. The graphite on the back transfers to the wood.':
        'Pégala boca arriba sobre la tabla y repasa las líneas. El grafito del reverso pasa a la madera.',
    '<b>Method 3: heat transfer</b> (for solid-point pens)':
        '<b>Método 3: transferencia por calor</b> (para pirógrafos de punta sólida)',
    'Print a <b>mirrored</b> copy on a laser printer (inkjet does not work). Tape it face down and rub it with a transfer tip at low heat; the toner melts onto the wood. Practice on scrap first.':
        'Imprime una copia <b>en espejo</b> con una impresora láser (la de tinta no sirve). Pégala boca abajo y frótala con una punta de transferencia a poco calor; el tóner se derrite sobre la madera. Practica antes en madera de prueba.',
    'Avoid carbon paper':
        'Evita el papel carbón',
    'Office carbon paper leaves waxy ink that does not erase and can bleed into the wood when heated. Use graphite paper and erase leftover lines after burning.':
        'El papel carbón de oficina deja una tinta cerosa que no se borra y puede penetrar en la madera con el calor. Usa papel de grafito y borra las líneas que queden después de pirograbar.',
    'Which method?':
        '¿Qué método?',
    'Best when':
        'Mejor cuando',
    'Graphite paper':
        'Papel de grafito',
    'You are starting out, or the wood is light in color. Fast and clean.':
        'Estás empezando o la madera es de color claro. Rápido y limpio.',
    'Pencil rub-on':
        'Frotado con lápiz',
    'You have no transfer paper, or the pattern is small.':
        'No tienes papel de transferencia o la plantilla es pequeña.',
    'Heat transfer':
        'Transferencia por calor',
    'You use a solid-point pen and want very precise lines.':
        'Usas un pirógrafo de punta sólida y quieres líneas muy precisas.',
    'How dark a mark gets depends on three things. Learn to control them and you can burn anything:':
        'Lo oscura que queda una marca depende de tres cosas. Aprende a controlarlas y podrás pirograbar cualquier cosa:',
    '<b>Heat:</b> higher heat burns darker, but too much heat makes halos and rough lines.':
        '<b>Calor:</b> más calor oscurece más, pero demasiado calor crea halos y líneas ásperas.',
    '<b>Speed:</b> moving slowly burns darker, moving quickly burns lighter. Speed is your main control.':
        '<b>Velocidad:</b> moverse despacio oscurece, moverse rápido aclara. La velocidad es tu control principal.',
    '<b>Pressure:</b> press lightly, like writing with a soft pencil. Let the heat do the work. Pressing hard digs grooves and bends wire tips.':
        '<b>Presión:</b> presiona poco, como si escribieras con un lápiz blando. Deja que el calor haga el trabajo. Apretar fuerte hace surcos y dobla las puntas de hilo.',
    '<b>Starting settings</b> (wire-nib burner with a 1 to 10 dial)':
        '<b>Ajustes para empezar</b> (pirógrafo de punta de hilo con regulador del 1 al 10)',
    'Goal':
        'Objetivo',
    'Heat':
        'Calor',
    'Speed':
        'Velocidad',
    'Very light tone':
        'Tono muy claro',
    '2 to 3':
        '2 a 3',
    'Fast':
        'Rápido',
    'Light to medium shading':
        'Sombreado de claro a medio',
    '3 to 5':
        '3 a 5',
    'Medium':
        'Media',
    'Outlines':
        'Contornos',
    '4 to 6':
        '4 a 6',
    'Steady':
        'Constante',
    'Writing tip':
        'Punta de escritura',
    'Dark accents':
        'Acentos oscuros',
    '6 to 7':
        '6 a 7',
    'Slow':
        'Lento',
    'Writing or shading tip':
        'Punta de escritura o de sombrear',
    'Fine fur and feather strokes':
        'Trazos finos de pelo y plumas',
    'Quick flicks':
        'Toques rápidos',
    'Skew tip':
        'Punta de cuchillo',
    "Every burner, tip and board is different, so these are only starting points. Test on scrap from the same board and write your best settings in the <b>Burn notes</b> on each pattern's guide page.":
        'Cada pirógrafo, punta y tabla es distinto, así que esto es solo un punto de partida. Prueba en un resto de la misma tabla y apunta tus mejores ajustes en las <b>notas de pirograbado</b> de la guía de cada plantilla.',
    'Layers beat heat':
        'Capas mejor que calor',
    'For a dark area, make several light passes instead of one hot, slow pass. Layers give a smooth, rich tone. One hot pass gives a scorched, uneven patch that is hard to fix.':
        'Para una zona oscura, haz varias pasadas suaves en lugar de una sola pasada lenta y caliente. Las capas dan un tono suave y rico. Una pasada caliente deja una mancha quemada e irregular difícil de arreglar.',
    'Every pattern in this book is made from these six marks. The light-to-dark swatches show how each one builds tone.':
        'Todas las plantillas de este libro se hacen con estas seis marcas. Las muestras de claro a oscuro enseñan cómo cada una crea tono.',
    'Line work':
        'Trabajo de línea',
    'Thin, medium and bold lines. Vary the weight: bold for outer edges, thin for details.':
        'Líneas finas, medias y gruesas. Varía el grosor: gruesas para los bordes exteriores, finas para los detalles.',
    'Stippling':
        'Punteado',
    'Dots made by touching and lifting the writing tip. More dots, closer together, make darker tones. Great for skies and soft shadows.':
        'Puntos que se hacen tocando y levantando la punta de escritura. Más puntos, más juntos, dan tonos más oscuros. Ideal para cielos y sombras suaves.',
    'Hatching':
        'Rayado',
    'Parallel lines. Closer lines give darker tones. Follow the shape of the object.':
        'Líneas paralelas. Cuanto más juntas, más oscuro el tono. Sigue la forma del objeto.',
    'Crosshatching':
        'Rayado cruzado',
    'A second layer of lines crossing the first. Used for the deepest shadows.':
        'Una segunda capa de líneas que cruza la primera. Para las sombras más profundas.',
    'Pull strokes':
        'Trazos tirados',
    'Short strokes that start dark and flick out light. Lift the pen while still moving. For fur, feathers, grass and hair.':
        'Trazos cortos que empiezan oscuros y terminan claros con un toque. Levanta el lápiz sin dejar de moverlo. Para pelo, plumas, hierba y cabello.',
    'Scumbling':
        'Círculos (scumbling)',
    'Tiny overlapping circles. Gives a soft, rough texture for stone, bark, seeds and backgrounds.':
        'Pequeños círculos que se superponen. Da una textura suave y rugosa para piedra, corteza, semillas y fondos.',
    'A burn looks three-dimensional when it has a full range of tones: bare-wood highlights, soft middle tones and a few deep darks. A <b>value scale</b> is your map:':
        'Un pirograbado parece tridimensional cuando tiene toda la gama de tonos: luces de madera sin tocar, tonos medios suaves y algunos oscuros profundos. Una <b>escala de valores</b> es tu mapa:',
    'white':
        'blanco',
    'light':
        'claro',
    'medium':
        'medio',
    'dark':
        'oscuro',
    'darkest':
        'muy oscuro',
    '<b>Decide where the light comes from</b> before you start (usually the top left). Shadows fall on the opposite side.':
        '<b>Decide de dónde viene la luz</b> antes de empezar (normalmente de arriba a la izquierda). Las sombras caen en el lado contrario.',
    '<b>Save the highlights.</b> Bare wood is your brightest white. Once it is burned, it cannot be made lighter, so leave highlights untouched from the start.':
        '<b>Reserva las luces.</b> La madera sin tocar es tu blanco más brillante. Una vez pirograbada no se puede aclarar, así que deja las luces intactas desde el principio.',
    '<b>Build up slowly.</b> Shade the whole shadow area with one light layer, then add a second layer to the darker part, and a third only to the darkest part.':
        '<b>Construye poco a poco.</b> Sombrea toda la zona de sombra con una capa suave, luego añade una segunda capa en la parte más oscura y una tercera solo en la más oscura de todas.',
    '<b>Blend the edges.</b> Finish each shaded area with a lighter, faster pass where it meets a lighter area, so there are no hard steps.':
        '<b>Funde los bordes.</b> Termina cada zona sombreada con una pasada más suave y rápida donde se junta con una zona más clara, para que no haya saltos bruscos.',
    '<b>Step back.</b> Look at your piece from two meters away every 20 minutes. Tone is easier to judge from a distance.':
        '<b>Aléjate.</b> Mira tu pieza desde dos metros cada 20 minutos. El tono se juzga mejor a distancia.',
    'Squint test':
        'Prueba de entrecerrar los ojos',
    'Half-close your eyes and compare your board to the pattern. Squinting hides the detail and shows only light and dark, so you will quickly see which areas need another layer.':
        'Entrecierra los ojos y compara tu tabla con la plantilla. Al entrecerrarlos desaparece el detalle y solo ves claros y oscuros, así que verás enseguida qué zonas necesitan otra capa.',
    'We suggest the <b>Monarch on Milkweed</b> (pattern 5) as a first project. Plan about an hour.':
        'Te proponemos la <b>Monarca sobre algodoncillo</b> (plantilla 5) como primer proyecto. Calcula alrededor de una hora.',
    '<b>Prepare.</b> Sand a small basswood round and remove the dust. Open a window.':
        '<b>Prepara.</b> Lija una rodaja de tilo pequeña y quita el polvo. Abre una ventana.',
    '<b>Transfer</b> the outline with graphite paper. Erase any smudges with a kneaded eraser.':
        '<b>Transfiere</b> el contorno con papel de grafito. Borra las manchas con una goma moldeable.',
    '<b>Warm up.</b> Fit the writing tip, set the heat to about 4 and burn a few lines and dots on scrap or on the back.':
        '<b>Calienta.</b> Pon la punta de escritura, ajusta el calor a 4 más o menos y pirograba unas líneas y puntos en un resto o por detrás.',
    '<b>Hold the pen like a pencil</b>, a little further back than usual. Rest your hand on a paper towel.':
        '<b>Sujeta el lápiz como un lápiz normal</b>, un poco más atrás de lo habitual. Apoya la mano en una servilleta de papel.',
    '<b>Burn the outlines.</b> Start moving before the tip touches the wood and keep moving as you lift it, like a plane landing and taking off. This avoids dark dots at the start and end of each line.':
        '<b>Pirograba los contornos.</b> Empieza a moverte antes de que la punta toque la madera y sigue moviéndote al levantarla, como un avión que aterriza y despega. Así evitas puntos oscuros al principio y al final de cada línea.',
    '<b>Turn the board, not your hand.</b> Always pull the pen toward you in a comfortable direction.':
        '<b>Gira la tabla, no la mano.</b> Tira siempre del lápiz hacia ti en una dirección cómoda.',
    '<b>Burn with the grain when you can.</b> Going across the grain the tip bumps over hard rings; slow down a little there.':
        '<b>Pirograba a favor de la veta cuando puedas.</b> Al cruzar la veta la punta salta sobre los anillos duros; ahí ve un poco más despacio.',
    '<b>Add shading</b> with the shading tip at low heat, close to the body, fading out toward the wing edges.':
        '<b>Añade el sombreado</b> con la punta de sombrear a poco calor, cerca del cuerpo, difuminándolo hacia los bordes de las alas.',
    '<b>Clean the tip</b> every few minutes: let it cool a moment and wipe it on fine sandpaper or a leather strop. A dirty tip burns unevenly.':
        '<b>Limpia la punta</b> cada pocos minutos: deja que se enfríe un momento y pásala por lija fina o un asentador de cuero. Una punta sucia pirograba de forma irregular.',
    '<b>Let it cool, erase</b> the leftover pencil lines and admire your first burn!':
        '<b>Deja que se enfríe, borra</b> las líneas de lápiz que queden ¡y admira tu primer pirograbado!',
    'Wrong: tip stopped on the wood, leaving dark blobs at both ends':
        'Mal: la punta se detuvo sobre la madera y dejó manchas oscuras en los dos extremos',
    'Right: moving while touching down and lifting, leaving clean tapered ends':
        'Bien: en movimiento al apoyar y al levantar, con extremos limpios y afilados',
    'Everyone makes mistakes. Most of them can be fixed or hidden:':
        'Todo el mundo comete errores. La mayoría se pueden arreglar o disimular:',
    'Problem':
        'Problema',
    'Why it happens':
        'Por qué ocurre',
    'How to fix it':
        'Cómo arreglarlo',
    'Dark dots at the start or end of lines':
        'Puntos oscuros al principio o al final de las líneas',
    'The tip rested on the wood before moving or after stopping.':
        'La punta se apoyó en la madera antes de moverse o después de parar.',
    'Touch down and lift off while moving. Practice on scrap.':
        'Apoya y levanta mientras te mueves. Practica en madera de prueba.',
    'Line is too dark or wide':
        'La línea es demasiado oscura o ancha',
    'Heat too high or moving too slowly.':
        'Demasiado calor o movimiento demasiado lento.',
    'Scrape lightly with a craft knife blade held flat, then sand with fine paper.':
        'Raspa suavemente con la hoja de un cúter en plano y luego lija con papel fino.',
    'Line is uneven or shaky':
        'La línea es irregular o temblorosa',
    'Wrist too stiff, or going against a hard grain ring.':
        'Muñeca demasiado rígida, o contra un anillo duro de la veta.',
    'Move from the elbow, turn the board, slow down across the grain.':
        'Muévete desde el codo, gira la tabla y ve más despacio al cruzar la veta.',
    'Shading is blotchy':
        'El sombreado queda manchado',
    'Too much heat, dirty tip, or hand oils on the wood.':
        'Demasiado calor, punta sucia o grasa de las manos en la madera.',
    'Lower the heat, clean the tip and add more light layers.':
        'Baja el calor, limpia la punta y añade más capas suaves.',
    'Halo of brown around a line':
        'Halo marrón alrededor de una línea',
    'Heat too high for this wood.':
        'Calor demasiado alto para esta madera.',
    'Turn the heat down. Light halos sand away.':
        'Baja el calor. Los halos claros se quitan lijando.',
    'Pencil lines will not erase':
        'Las líneas de lápiz no se borran',
    'Graphite was pressed in or burned over.':
        'El grafito se apretó demasiado o se pirograbó encima.',
    'Use a kneaded eraser, then sand very lightly with 400 grit.':
        'Usa una goma moldeable y luego lija muy suavemente con grano 400.',
    'Wire tip bends or stops heating':
        'La punta de hilo se dobla o deja de calentar',
    'Pressing too hard, or the tip is loose.':
        'Presionas demasiado o la punta está floja.',
    'Press lightly. Check the screw contacts and replace worn tips.':
        'Presiona poco. Revisa los tornillos de contacto y cambia las puntas gastadas.',
    "When it can't be fixed":
        'Cuando no tiene arreglo',
    'Change the design instead. A dark spot can become a shadow, a leaf, a knot in the wood or a few extra stars. Nobody but you knows what the pattern looked like.':
        'Cambia el diseño. Una mancha oscura puede convertirse en una sombra, una hoja, un nudo de la madera o unas cuantas estrellas más. Nadie más que tú sabe cómo era la plantilla.',
    'A finish protects your work and makes the burned tones look richer.':
        'Un acabado protege tu trabajo y hace que los tonos pirograbados se vean más ricos.',
    '<b>Erase</b> any transfer lines and sand the unburned areas very lightly with 400 grit. Brush off the dust.':
        '<b>Borra</b> las líneas de transferencia y lija muy suavemente las zonas sin pirograbar con grano 400. Quita el polvo con un pincel.',
    '<b>Optional color:</b> add watercolor, watercolor pencils or thinned acrylics now, before sealing.':
        '<b>Color opcional:</b> añade ahora acuarela, lápices acuarelables o acrílicos diluidos, antes de sellar.',
    '<b>Seal</b> with one of the finishes below. Test on scrap first: some finishes darken the wood.':
        '<b>Sella</b> con uno de los acabados de abajo. Prueba antes en madera de prueba: algunos acabados oscurecen la madera.',
    '<b>Add a hanger</b> on the back (a sawtooth hanger or a drilled hole with a ribbon) once it is dry.':
        '<b>Añade un colgador</b> por detrás (un colgador de sierra o un agujero con una cinta) cuando esté seco.',
    'Finish':
        'Acabado',
    'Look':
        'Aspecto',
    'Best for':
        'Ideal para',
    'Clear matte or satin spray':
        'Spray transparente mate o satinado',
    'Natural, does not yellow much':
        'Natural, amarillea poco',
    'Wall art, plaques, ornaments. Use thin coats.':
        'Cuadros, placas, adornos. Usa capas finas.',
    'Danish oil or tung oil':
        'Aceite danés o aceite de tung',
    'Warm, deepens the wood color':
        'Cálido, intensifica el color de la madera',
    'Boards, boxes, rustic pieces.':
        'Tablas, cajas, piezas rústicas.',
    'Beeswax or furniture wax':
        'Cera de abejas o cera para muebles',
    'Soft, natural sheen':
        'Brillo suave y natural',
    'Spoons and items that are handled often.':
        'Cucharas y objetos que se tocan a menudo.',
    'Spar urethane':
        'Barniz marino de poliuretano',
    'Glossy, very tough':
        'Brillante, muy resistente',
    'Outdoor signs.':
        'Carteles de exterior.',
    '<b>Gift ideas</b>':
        '<b>Ideas para regalar</b>',
    'House signs with a family name (see the frame patterns), coasters, recipe boards, keepsake boxes, Christmas ornaments on small rounds, pet memorial plaques, bookmarks on thin veneer, and personalized wedding or birth signs.':
        'Carteles para la casa con el apellido de la familia (ver las plantillas de marcos), posavasos, tablas de recetas, cajas de recuerdos, adornos de Navidad en rodajas pequeñas, placas en memoria de mascotas, marcapáginas en chapa fina y carteles personalizados de boda o de nacimiento.',
    '<b>Caring for burned pieces</b>':
        '<b>Cuidado de las piezas pirograbadas</b>',
    'Keep finished pieces out of strong direct sunlight: over the years, sun fades burned tones and yellows the wood. Dust with a soft dry cloth. Burned kitchen items should be hand-washed and oiled now and then, never put in the dishwasher.':
        'Mantén las piezas terminadas lejos de la luz solar directa e intensa: con los años, el sol aclara los tonos pirograbados y amarillea la madera. Quita el polvo con un paño suave y seco. Los utensilios de cocina pirograbados se lavan a mano y se aceitan de vez en cuando, nunca en el lavavajillas.',
    'Practice: line control':
        'Práctica: control de línea',
    'Part 2 · Practice pages':
        'Parte 2 · Páginas de práctica',
    'Transfer this page to a scrap board and burn over the grey lines. Try each row at three heat settings. Aim for even lines with clean ends.':
        'Transfiere esta página a una tabla de prueba y pirograba sobre las líneas grises. Prueba cada fila con tres ajustes de calor. Busca líneas uniformes con extremos limpios.',
    'Straight lines':
        'Líneas rectas',
    'Long curves':
        'Curvas largas',
    'Waves':
        'Ondas',
    'Zigzag':
        'Zigzag',
    'Loops':
        'Bucles',
    'Circles':
        'Círculos',
    'Dots in a row':
        'Puntos en fila',
    'Short flicks':
        'Toques cortos',
    'Spirals':
        'Espirales',
    'Practice: tones and textures':
        'Práctica: tonos y texturas',
    'Transfer the boxes to scrap wood. Fill each value scale from white to darkest using only the technique named. Compare them: which one gives you the smoothest steps?':
        'Transfiere los recuadros a madera de prueba. Rellena cada escala de valores de blanco a muy oscuro usando solo la técnica indicada. Compáralas: ¿cuál te da los pasos más suaves?',
    'Shading tip (smooth)':
        'Punta de sombrear (suave)',
    'TEXTURE SAMPLER':
        'MUESTRARIO DE TEXTURAS',
    'Fur (pull strokes)':
        'Pelo (trazos tirados)',
    'Feathers':
        'Plumas',
    'Tree bark':
        'Corteza de árbol',
    'Stone (scumbling)':
        'Piedra (círculos)',
    'Water':
        'Agua',
    'Grass':
        'Hierba',
    'PATTERN {0} OF {1}  ·  BURN GUIDE':
        'PLANTILLA {0} DE {1}  ·  GUÍA DE PIROGRABADO',
    'TIME':
        'TIEMPO',
    'BOARD SIZE':
        'TAMAÑO DE LA TABLA',
    'TIPS':
        'PUNTAS',
    'TECHNIQUES':
        'TÉCNICAS',
    'Step by step':
        'Paso a paso',
    'Pro tip for this pattern':
        'Consejo profesional para esta plantilla',
    'MY BURN NOTES':
        'MIS NOTAS DE PIROGRABADO',
    'Date':
        'Fecha',
    'Board size':
        'Tamaño de la tabla',
    'Tips used':
        'Puntas usadas',
    'Heat: light':
        'Calor: claro',
    'medium / dark':
        'medio / oscuro',
    'Time spent':
        'Tiempo empleado',
    'Gift for':
        'Regalo para',
    'Thank you':
        'Gracias',
    'We hope this book helps you create pieces you are proud of, and gifts people will keep for years.':
        'Esperamos que este libro te ayude a crear piezas de las que te sientas orgulloso y regalos que la gente guarde durante años.',
    'If it helped you, please consider leaving an honest review. Reviews help other beginners find the right book, and your feedback shapes the next edition.':
        'Si te ha sido útil, considera dejar una reseña sincera. Las reseñas ayudan a otros principiantes a encontrar el libro adecuado, y tu opinión da forma a la próxima edición.',
    'Happy burning!':
        '¡Feliz pirograbado!',
    'Scan a code with your phone camera to download every pattern in this book, plus {0} bonus designs. If the main download does not work, use the backup download.':
        'Escanea un código con la cámara de tu teléfono para descargar todas las plantillas de este libro, más {0} diseños extra. Si la descarga principal no funciona, usa la descarga de respaldo.',
    'Main download':
        'Descarga principal',
    'Backup download':
        'Descarga de respaldo',
}
