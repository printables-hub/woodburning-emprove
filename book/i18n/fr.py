"""French edition of the book. Used by build_book.py --lang fr.

STRINGS maps the English text in build_book.py to its translation; the other
tables translate the data in patterns.py."""

TITLE = 'Modèles de pyrogravure'
SUBTITLE = '65 modèles de pyrogravure ombrés avec un guide pas à pas pour chaque motif'
TAGLINE = "Guide du débutant · Pages d'exercices · Du facile à l'avancé · Motifs bonus gratuits à imprimer"

LEVELS = {'Easy': 'Facile', 'Medium': 'Intermédiaire', 'Advanced': 'Avancé'}

LEVEL_INFO = {'Easy': {'time': '1 à 2 heures',
          'size': '15 à 20 cm',
          'intro': 'Des contours nets et des ombres simples. Commencez ici, même si vous avez déjà '
                   "pyrogravé\xa0: ces modèles sont le meilleur moyen d'apprendre comment se comporte votre "
                   'appareil.'},
 'Medium': {'time': '2 à 4 heures',
            'size': '20 à 25 cm',
            'intro': 'Plus de textures et plus de valeurs. Vous combinerez traits tirés, hachures et '
                     'pointillé sur une même pièce.'},
 'Advanced': {'time': '4 à 8 heures ou plus',
              'size': '25 à 30 cm',
              'intro': 'Des détails riches et toute la gamme des valeurs, du blanc au brun profond. Prenez '
                       'votre temps et gravez en plusieurs séances.'}}

KINDS = {'fur': {'nibs': "Pointe d'écriture (bille), pointe d'ombrage, petite pointe couteau",
         'tech': 'Traits tirés, superposition, ombre douce',
         'steps': ['Transférez le contour, les yeux, le nez et quelques lignes qui indiquent le sens du '
                   'poil.',
                   "Gravez d'abord les yeux et le nez avec la pointe d'écriture à chaleur moyenne. Laissez "
                   'un petit point de bois nu dans chaque œil comme reflet.',
                   'Gravez la fourrure par petits traits tirés dans le sens du poil. Commencez par les zones '
                   'les plus foncées (autour des yeux, sous le menton, dans les oreilles) et lancez le trait '
                   "vers l'extérieur.",
                   'Foncez les ombres en ajoutant des couches de traits, pas en montant la chaleur.',
                   "Terminez par un passage léger de la pointe d'ombrage sur le côté ombré pour tout "
                   'fondre.']},
 'feathers': {'nibs': "Pointe d'écriture (bille), pointe couteau, pointe d'ombrage",
              'tech': 'Rangées de plumes, lignes fines, ombre en couches',
              'steps': ["Transférez le contour, l'œil, le bec et les bords des principaux groupes de plumes.",
                        "Gravez d'abord l'œil et le bec. Gardez un reflet de bois nu dans l'œil.",
                        'Travaillez une rangée de plumes à la fois. Chaque plume est plus foncée à sa base, '
                        'là où elle passe sous la suivante.',
                        'Ajoutez les fines barbes avec la pointe couteau, en biais depuis le centre de '
                        'chaque grande plume.',
                        'Accentuez les ombres à la jonction des ailes et du corps et sous la tête avec '
                        'quelques couches de plus.']},
 'wings': {'nibs': "Pointe d'écriture (bille), pointe d'ombrage",
           'tech': 'Contours, nervures fines, pointillé',
           'steps': ['Transférez le corps, le bord des ailes et les nervures principales.',
                     "Gravez les contours d'un trait moyen et régulier. Gravez les nervures plus fines et "
                     'plus claires.',
                     "Gravez la même partie sur les deux ailes l'une après l'autre (tournez la planche), "
                     'pour que les deux côtés se ressemblent.',
                     "Remplissez les motifs des ailes de pointillé ou d'ombre douce. Laissez de grandes "
                     'zones nues pour le contraste.',
                     'Gravez le corps en dernier, avec de petits cercles ou de petits traits pour un aspect '
                     'duveteux.']},
 'flower': {'nibs': "Pointe d'écriture (bille), pointe d'ombrage",
            'tech': 'Ombre des pétales, dégradés, tracé',
            'steps': ['Transférez les contours des pétales, des feuilles et de la tige.',
                      "Gravez tous les contours d'un trait léger et régulier.",
                      'Ombrez chaque pétale plus foncé à sa base et là où il passe sous un autre, en dégradé '
                      'vers le bord.',
                      'Laissez un fin liseré nu le long des bords de pétales enroulés\xa0: ils semblent '
                      'ainsi accrocher la lumière.',
                      'Ajoutez les nervures des feuilles en dernier, par petits traits légers depuis la '
                      'nervure centrale.']},
 'mandala': {'nibs': "Pointe d'écriture (bille), pointe d'ombrage",
             'tech': 'Trait régulier, pointillé, ombre répétée',
             'steps': ['Transférez avec soin. Marquez le centre et vérifiez que les cercles sont bien ronds.',
                       "Gravez d'abord tous les contours au même réglage, pour que chaque ligne ait la même "
                       'épaisseur.',
                       "Travaillez du centre vers l'extérieur et tournez la planche à chaque section. Gardez "
                       'la main dans la même position confortable.',
                       "Ombrez les motifs répétés un anneau à la fois, pour qu'ils soient identiques dans un "
                       'même anneau.',
                       'Utilisez le pointillé pour les fonds et réservez les tons les plus foncés aux creux '
                       'les plus profonds.']},
 'scales': {'nibs': "Pointe d'écriture (bille), pointe d'ombrage",
            'tech': 'Ombre des écailles, contours, dégradés',
            'steps': ["Transférez le contour et les principales rangées d'écailles ou de plaques.",
                      "Gravez les contours d'un trait moyen.",
                      'Ombrez chaque écaille ou plaque plus foncée sur un bord et plus claire au centre. '
                      'Choisissez toujours le même côté.',
                      'Avancez le long du corps par rangées, pour que la lumière vienne toujours du même '
                      'côté.',
                      'Foncez les zones où le corps tourne ou passe sous quelque chose.']},
 'scene': {'nibs': "Pointe d'écriture (bille), pointe d'ombrage, pointe couteau",
           'tech': "Profondeur, pointillé, hachures, texture d'écorce",
           'steps': ['Transférez les formes principales\xa0: bâtiments, arbres, horizon et chemin ou eau.',
                     "Gravez d'abord ce qui est le plus proche, avec les traits les plus forts et le plus de "
                     'détails.',
                     "Gravez les éléments lointains plus clairs et moins détaillés. C'est ce qui donne de la "
                     'profondeur à une scène.',
                     'Gravez le ciel en pointillé léger et laissez la lune, les étoiles et les fenêtres '
                     'éclairées en bois nu.',
                     "Utilisez des traits tirés verticaux pour l'écorce et des lignes horizontales avec de "
                     "petits espaces pour l'eau."]},
 'figure': {'nibs': "Pointe d'écriture (bille), pointe d'ombrage",
            'tech': 'Plis du tissu, ombre douce, hachures',
            'steps': ['Transférez le contour du personnage, le visage et les plis principaux.',
                      'Gravez le visage très légèrement. Un visage est plus beau avec peu de lignes et une '
                      'ombre douce.',
                      'Gravez les plis par longs traits qui suivent le tissu\xa0: foncé dans le creux de '
                      'chaque pli, clair sur la partie bombée.',
                      'Construisez les zones les plus foncées lentement, en plusieurs couches légères.',
                      'Terminez le fond en dernier, en le gardant plus clair que le personnage.']},
 'object': {'nibs': "Pointe d'écriture (bille), pointe d'ombrage, pointe couteau",
            'tech': 'Reflets, hachures croisées, texture',
            'steps': ["Transférez les contours et marquez l'emplacement des reflets d'un léger X au crayon "
                      '(ils resteront nus).',
                      "Gravez les contours d'un trait moyen.",
                      'Ombrez chaque objet de son côté le plus foncé vers le reflet.',
                      'Utilisez les hachures croisées pour les ombres les plus profondes et laissez les '
                      'reflets en bois nu.',
                      'Ajoutez les petits détails de texture (fil du bois, poils, fissures) en dernier.']},
 'nature': {'nibs': "Pointe d'écriture (bille), pointe d'ombrage",
            'tech': 'Traits de texture, pointillé, ombre',
            'steps': ['Transférez les formes principales.',
                      "Gravez les contours d'un trait léger et régulier.",
                      'Ombrez les dessous et les zones qui tournent le dos à la lumière.',
                      "Ajoutez de la texture\xa0: lignes d'écorce, points de mousse et petits coups pour "
                      "l'herbe.",
                      "Vérifiez l'équilibre de loin et ne foncez que là où il faut plus de profondeur."]},
 'frame': {'nibs': "Pointe d'écriture (bille), pointe d'ombrage, pointe calligraphie (facultative)",
           'tech': "Tracé d'ornements, pointillé, lettrage",
           'steps': ['Transférez le cadre. Écrivez au crayon votre nom, une date ou une citation au centre '
                     "et vérifiez l'espacement.",
                     "Gravez d'abord les contours du cadre en tournant la planche au fur et à mesure.",
                     "Ombrez le cadre\xa0: plus foncé là où les volutes s'enroulent, clair sur les parties "
                     'en relief.',
                     "Gravez le texte en dernier avec la pointe d'écriture à chaleur moyenne, lentement et "
                     'régulièrement.',
                     'Effacez les traits de crayon une fois le bois refroidi.']}}

TITLES = {'27cbe356': 'Balbuzard sur bois flotté',
 '86828dcc': 'Écureuil et son gland',
 'd10bf0aa': 'Chalet sous la neige',
 'f09e33b6': 'Colibri et volubilis',
 '0c14dec0': 'Monarque sur asclépiade',
 '8a4b42d0': 'Mandala nœud de lotus',
 'a7c2c4e1': 'Chien fidèle',
 '2690b217': 'Cerf de Virginie',
 'b9c4ac84': 'Papillon rayonnant',
 '3f754877': 'Tortue verte',
 'fef879c6': 'Grand voilier',
 '05a79c53': 'Sentier en forêt',
 '80640ccf': "Bison d'Amérique",
 'ef999a47': "Esprit de l'arbre",
 '493958de': 'Sirène',
 'a1036ca0': 'Libellule étoilée',
 '0a110fc7': "Lièvre d'Amérique",
 '45004706': 'Porc-épic sur un tronc',
 '5abb9349': 'Tête de renard',
 '6ba6ccf2': 'Cardinal sur cornouiller',
 '1b147579': 'Raton laveur sur une souche',
 '5a15a3d6': 'Mandala soleil et lune',
 'e96ccc9e': 'Loup sur le rocher',
 '4a0450b7': "Canard branchu sur l'étang",
 'e5dae120': 'Abeille',
 'cfe78d65': 'Chapeau et balai',
 '2fc9c24e': "Hibou à l'auréole",
 '06883a5b': 'Vieilles bouteilles',
 '0d511ec7': 'Visage de lotus',
 'f86c21f2': 'Ours à la lune',
 '5ff64a7c': 'Soleil souriant',
 '198420ca': 'Cadre rond',
 'a7426923': 'Épéiste encapuchonné',
 '14839fc9': 'Mandala étoile',
 '81ca6074': "Portrait d'aigle",
 'ae932cf6': 'Fantôme de la forêt',
 '9b8ce79e': 'Pieuvre',
 '15582970': 'Nœud de chaîne',
 'ed40b9b2': 'Dague et étoile',
 '3b43ab01': 'Chat aux étoiles',
 'd2b16b58': 'Soleil tournesol',
 '4eab0edc': 'Cadre orné pour un prénom',
 '3a90b1c0': 'Licorne ailée',
 '69508c4b': 'Village au clair de lune',
 'fe38832c': 'Dragon enroulé',
 'e9e58f37': 'Mandala lune et étoiles',
 '511f123d': 'Papillon en fleurs',
 '94c23c63': 'Cabane dans les bois',
 '104cd291': 'Médaillon tulipe',
 '2e0a30c6': 'Œil de dragon',
 'fea850e1': 'Voyageur masqué',
 '2fb5fd27': 'Arbre de vie',
 '3b9b4b80': 'Hibou en vol',
 '003d8f90': 'Village sous les étoiles',
 '9876608e': 'Bouquetin bondissant',
 '77befcd9': 'Grizzly sur un rocher',
 '2cb6b186': 'Chat tigré rayonnant',
 '50c7c7c1': 'Arbre au clair de lune',
 '82717b4a': "Portrait d'ours",
 '1d2a057f': 'Papillon et fleurs',
 'd9f5a6ca': 'Papillon tribal',
 '9b80fd97': 'Lion rugissant',
 '64d7d37c': 'Lion majestueux',
 'd02ed807': 'Aigle aux fleurs',
 '3152be88': 'Dragon tribal',
 'aa9f493e': 'Papillon lune',
 '1fcaeda8': 'Champignons',
 '6353674d': 'Colibri et fleurs trompettes',
 '5ea5ccad': 'Papillon simple',
 'ac8b9bed': 'Tortue de mer',
 'd82a41a6': 'Tête de cheval',
 '3a373537': 'Lapin dans les fleurs',
 'b03a3998': 'Petit hérisson',
 'c69e11d9': 'Rose classique',
 '6386a97c': 'Tournesol',
 '9892638d': 'Tulipe et rayons',
 '75314e80': 'Libellule',
 '4ac7b4d3': "Alligator d'Amérique",
 '3bbe6ac6': 'Tatou sur un chemin de sable',
 '251d9123': 'Blaireau',
 'a68e173c': 'Pygargue sur une branche de pin',
 '8154fb04': "Castor près de l'étang",
 '0513411d': "Martin-pêcheur d'Amérique",
 '1f1de242': 'Béluga',
 'c053d54d': "Mouflon d'Amérique",
 '0d36cca2': 'Geai bleu et glands',
 'aa14942c': 'Lynx roux sur un rocher',
 'dcbb2b9a': 'Wapiti mâle',
 '614b3066': 'Orignal dans le marais',
 'fd4cfd40': 'Bernache du Canada',
 '25568dde': 'Caribou dans la toundra',
 '5003f2cd': "Jaseur d'Amérique",
 '7ea7f3f1': 'Tamia',
 'c1c2a373': 'Pécari à collier',
 'e93239f6': 'Plongeon huard',
 '1e51cf02': 'Coyote sur la crête',
 'cbdbaf67': 'Cerf de Virginie mâle',
 '46b881d5': 'Tortue-boîte de Caroline',
 '4f65d503': "Putois d'Amérique",
 '3404a3cd': 'Monstre de Gila',
 '2aabae1d': 'Aigle royal',
 '72bbf20c': 'Loup gris',
 '273d5201': 'Marmotte commune',
 '3e95b5f4': 'Phoque commun',
 '7e748874': 'Buse sur une corniche',
 '84443e10': 'Héron dans le marais',
 '8d282059': 'Baleine à bosse',
 '9fdf3035': 'Canard colvert',
 '22f9b2d6': 'Lamantin',
 '24b6a0c2': 'Vison',
 'f9026099': 'Chèvre des montagnes',
 '256da443': 'Puma au repos',
 '28f7ef30': 'Bœuf musqué',
 '13f4aff5': 'Opossum sur une branche',
 'd083078b': 'Orque qui saute',
 '7e230886': "Grand-duc d'Amérique",
 'eedd3f12': 'Pélican sur un pieu',
 '9201f78e': 'Faucon pèlerin',
 '05137da9': 'Pika et fleurs sauvages',
 '06f39a46': 'Martre',
 '588e9338': 'Ours polaire',
 'd468229c': 'Chien de prairie',
 '7c9961f6': "Antilope d'Amérique",
 'b35292df': 'Macareux moine',
 '689e5bd0': 'Serpent à sonnette',
 'f991b473': 'Renard roux',
 '29c624a9': 'Bassaris rusé',
 '2bd11948': 'Loutre de rivière',
 '91b4ac36': 'Grand géocoucou',
 'c9c31de3': "Merle d'Amérique",
 'b25dda5b': 'Grue du Canada',
 '94a694ce': 'Salamandre maculée',
 'd04ecf63': 'Mouffette rayée',
 '60c7d771': 'Morse sur la banquise',
 '74ab364b': 'Dindon sauvage',
 '2f53e6e0': 'Carcajou',
 '92d03813': 'Grand pic'}

TIPS = {'27cbe356': "L'aile foncée et la bande de l'œil portent ce motif. Construisez-les en trois passages légers "
             "plutôt qu'un seul passage chaud pour garder des bords de plumes nets.",
 '86828dcc': "Lancez les poils de la queue en longues courbes depuis le milieu de la queue vers l'extérieur. "
             "Gardez le bord de la queue clair pour qu'il paraisse duveteux.",
 'd10bf0aa': "La neige, c'est le bois nu. Ombrez seulement les ombres sur la neige, sous les arbres et sous "
             'le toit du chalet, en pointillé léger.',
 'f09e33b6': 'Gardez les ailes claires en ne gravant que les lignes des plumes. La gorge et le dos plus '
             "foncés donnent l'impression que les ailes bougent.",
 '0c14dec0': "Gravez d'abord les nervures foncées des ailes et laissez les cellules entre elles claires. Les "
             'points blancs du bord des ailes restent en bois nu.',
 '8a4b42d0': "Marquez le centre d'un point de crayon et gravez une section, puis tournez la planche et "
             'recommencez. Toutes les sections seront identiques.',
 'a7c2c4e1': 'Regardez une photo de votre propre chien. Un petit détail, comme une médaille avec un nom, en '
             'fait un cadeau.',
 '2690b217': "Gravez d'abord les bois tant que votre main est fraîche. N'ombrez qu'un côté de chaque "
             "andouiller pour qu'il paraisse rond.",
 'b9c4ac84': "Gravez d'abord le papillon, puis les rayons. Arrêtez les rayons juste avant les ailes pour que "
             'le papillon reste lisible.',
 '3f754877': 'Foncez chaque plaque de la carapace vers ses bords et gardez le centre plus clair. Cette seule '
             'astuce rend la carapace bombée.',
 'fef879c6': "Gravez les voiles très légèrement avec une ombre douce d'un côté. Gardez les tons foncés pour "
             'la coque et les vagues dessous.',
 '05a79c53': "Les arbres au loin doivent être plus clairs et moins détaillés que ceux du premier plan. C'est "
             'ce qui crée la profondeur.',
 '80640ccf': 'Faites de petits cercles serrés sur la tête et la bosse, et des traits plus longs et plus '
             "clairs sur l'arrière. Le contraste met en valeur le pelage hirsute.",
 'ef999a47': "Utilisez de longs traits comme de l'écorce pour la barbe et une ombre plus foncée dans les "
             'fentes profondes pour que le visage paraisse sculpté.',
 '493958de': 'Gravez les cheveux en longs traits en S. Ombrez les écailles de la queue rangée par rangée, '
             'plus foncées sur le bord inférieur de chaque écaille.',
 'a1036ca0': "Laissez les petites étoiles en bois nu et pointillez le fond autour d'elles. Ne gravez pas les "
             'étoiles.',
 '0a110fc7': "Ce lièvre est presque blanc\xa0: gardez l'ombre légère. Gravez plus foncés l'œil, le bout des "
             "oreilles et l'ombre sous le corps.",
 '45004706': "Tirez chaque piquant du corps vers l'extérieur en levant à la pointe. Superposez les "
             'piquants\xa0: plus foncés à la base, plus clairs vers les pointes.',
 '5abb9349': 'Le poil blanc des joues et du poitrail reste presque nu. Foncez seulement la zone juste autour '
             "pour qu'il ressorte.",
 '6ba6ccf2': "Le masque noir du visage est l'endroit le plus foncé de la page. Gravez-le en dernier, après "
             "le reste de l'oiseau, pour juger de l'intensité nécessaire.",
 '1b147579': 'Allez doucement sur le masque autour des yeux. Laissez un fin anneau clair autour de chaque '
             "œil pour qu'il brille dans le masque foncé.",
 '5a15a3d6': "Gravez la lune un peu plus claire que le motif solaire autour, pour qu'elle attire le regard.",
 'e96ccc9e': 'Gravez le rocher en hachures croisées rugueuses et le loup en traits tirés doux\xa0; le '
             'contraste fait ressortir le loup.',
 '4a0450b7': 'Chaque zone de couleur devient un ton différent. Prévoyez 4 tons avant de commencer\xa0: '
             'bandes blanches, poitrine claire, dos moyen, tête foncée.',
 'e5dae120': 'Faites de petits cercles pour le corps duveteux et des lignes très fines et claires pour les '
             'nervures des ailes.',
 'cfe78d65': "Gravez les brins du balai en longs traits rapides depuis la ligature vers l'extérieur, plus "
             'foncés près de la ligature.',
 '2fc9c24e': "Gardez l'auréole claire et régulière. Un anneau de fin pointillé est plus doux qu'une ligne "
             'foncée continue.',
 '06883a5b': "Le verre, c'est une affaire de reflets\xa0: laissez de longues bandes claires non gravées sur "
             'chaque bouteille et foncez les bords.',
 '0d511ec7': 'Gardez le visage très clair avec seulement une ombre douce. Mettez plus de détails et de foncé '
             'dans les pétales autour.',
 'f86c21f2': "Gravez le croissant de lune sur le front très légèrement, pour qu'il se lise comme une marque "
             'et non comme un trou.',
 '5ff64a7c': "Ombrez les rayons du visage vers l'extérieur et gardez le visage plus clair pour que le "
             'sourire reste bien lisible.',
 '198420ca': "Gravez une courte citation, une date de mariage ou le nom d'un animal au centre. Centrez le "
             'texte en pliant une copie papier en deux.',
 'a7426923': "Gravez les volutes de fumée à très faible chaleur et par traits rapides pour qu'elles "
             'paraissent douces et en mouvement.',
 '14839fc9': 'Utilisez le même réglage pour chaque répétition. Notez-le dans vos notes pour pouvoir y '
             'revenir.',
 '81ca6074': 'Chaque plume est plus foncée à sa base, là où elle passe sous la suivante. Travaillez par '
             'rangées du bec vers la poitrine.',
 'ae932cf6': 'La robe du personnage est plus foncée au centre et se fond dans les arbres. Construisez-la '
             'lentement en nombreuses couches légères.',
 '9b8ce79e': "Ombrez sous chaque tentacule là où il s'enroule, et laissez les ventouses en cercles clairs "
             "avec un bord foncé d'un côté.",
 '15582970': 'Chaque maillon passe dessus puis dessous le suivant. Foncez le maillon du dessous juste là où '
             'il disparaît.',
 'ed40b9b2': "Laissez une fine ligne claire non gravée le long de la lame. Ce reflet lui donne l'aspect du "
             'métal.',
 '3b43ab01': 'Laissez un minuscule point non gravé dans chaque œil comme reflet. Il donne vie au chat.',
 'd2b16b58': 'Ombrez chaque pétale plus foncé à sa base, là où il rejoint le visage, et plus clair à la '
             'pointe.',
 '4eab0edc': "Le centre vide est fait pour un prénom, une date ou une initiale. Écrivez d'abord les lettres "
             "au crayon, puis gravez-les avec la pointe d'écriture.",
 '3a90b1c0': 'Gravez les plumes des ailes par rangées, plus foncées là où chaque rangée passe sous celle du '
             'dessus.',
 '69508c4b': 'Gravez le ciel en pointillé léger et régulier et laissez la lune et les étoiles nues. Gardez '
             'les murs des maisons plus clairs que les toits.',
 'fe38832c': 'Travaillez les écailles par rangées le long du corps. Chaque écaille reçoit un bord foncé du '
             'côté opposé à la lumière.',
 'e9e58f37': "Gravez d'abord tous les contours au même réglage, puis faites les ombres anneau par anneau, du "
             "centre vers l'extérieur.",
 '511f123d': "Beaucoup de fleurs se chevauchent\xa0: ombrez là où un pétale passe sous un autre. C'est ce "
             'qui crée la profondeur.',
 '94c23c63': "Laissez les fenêtres nues et pointillez doucement autour. La cabane semblera éclairée d'une "
             'lumière chaude.',
 '104cd291': "Gravez d'abord la bordure ronde, puis la tulipe. Tourner la planche en avançant garde le "
             'cercle régulier.',
 '2e0a30c6': "Commencez par la pupille et l'œil, puis construisez les écailles vers l'extérieur. Gardez un "
             "reflet clair non gravé sur le globe de l'œil.",
 'fea850e1': 'Les plis du tissu\xa0: gravez foncé dans le creux de chaque pli et laissez la partie bombée '
             'claire. Suivez le pli par longs traits.',
 '2fb5fd27': 'Branches et racines se répondent. Gravez une branche, puis la racine correspondante, pour '
             'garder les deux côtés équilibrés.',
 '3b9b4b80': "Gravez chaque grande plume de l'aile d'un seul trait régulier. Des traits courts et hachés "
             'font désordre sur les grandes plumes.',
 '003d8f90': 'Le ciel tourbillonnant demande de la patience\xa0: gravez les tourbillons en longs traits '
             'courbes, tous dans le même sens.',
 '9876608e': 'Gardez les étoiles autour du bouquetin claires. Un animal foncé sur un fond clair montre le '
             'mieux le mouvement.',
 '77befcd9': "Faites d'abord les grandes ombres avec la pointe d'ombrage, puis ajoutez les traits de "
             "fourrure par-dessus avec la pointe d'écriture. Gardez la tête plus claire que le corps.",
 '2cb6b186': 'Gravez les rayures du chat tigré en traits tirés dans le sens du poil, jamais en aplats.',
 '50c7c7c1': 'Laissez la pleine lune en bois nu. Un anneau doux de pointillé autour la fait briller.',
 '82717b4a': "La fourrure d'ours est épaisse\xa0: faites des traits tirés plus longs qui se chevauchent et "
             'construisez les zones foncées en trois ou quatre couches légères.',
 '1d2a057f': "Gardez les fleurs plus claires que le papillon pour qu'il soit clairement le sujet principal.",
 'd9f5a6ca': 'Des formes franches comme celles-ci sont plus belles avec une ombre lisse et régulière. '
             "Utilisez la pointe d'ombrage à basse chaleur et remplissez lentement par petits cercles.",
 '9b80fd97': 'Ombrez la gueule ouverte en couches. Laissez les dents en bois nu avec un fin contour foncé '
             'pour un contraste maximal.',
 '64d7d37c': "La crinière est faite de nombreuses boucles. Gravez chaque boucle plus foncée à l'intérieur de "
             'la courbe et en dégradé vers la pointe.',
 'd02ed807': "Ombrez les fleurs en douceur et gardez vos tons les plus foncés pour l'œil et le bord du bec "
             "de l'aigle.",
 '3152be88': "Gravez le contour à vitesse constante pour que l'épaisseur du trait ne change jamais. "
             "Remplissez ensuite les formes d'une ombre lisse et uniforme."}

STRINGS = {
    "Don't cut up your book":
        'Ne découpez pas votre livre',
    'Free printable patterns':
        'Modèles gratuits à imprimer',
    'Every pattern in this book is also available as a <b>printable PDF</b>. Print a pattern at any size, as many times as you like, and keep this book whole for reference.':
        'Chaque modèle de ce livre existe aussi en <b>PDF à imprimer</b>. Imprimez un modèle à la taille voulue, autant de fois que vous le souhaitez, et gardez votre livre intact pour vous y référer.',
    '<b>Bonus:</b> the download also includes {0} extra wildlife and practice designs that are not printed in this book.':
        "<b>Bonus\xa0:</b> le téléchargement contient aussi {0} motifs supplémentaires d'animaux sauvages et d'exercices qui ne sont pas imprimés dans ce livre.",
    'Scan the code with your phone camera to download it:':
        "Scannez le code avec l'appareil photo de votre téléphone pour le télécharger\xa0:",
    'Printing tips':
        "Conseils d'impression",
    'Print on plain paper at 100% ("actual size") for the size shown in the book. To fit a smaller or larger board, use the scale setting of your printer or a copy shop: 80% for a smaller piece, 120 to 150% for a bigger one. Measure your board first, then choose the size.':
        "Imprimez sur du papier ordinaire à 100 % («\xa0taille réelle\xa0») pour obtenir la taille indiquée dans le livre. Pour une planche plus petite ou plus grande, utilisez la mise à l'échelle de votre imprimante ou d'une boutique de photocopie\xa0: 80 % pour une petite pièce, 120 à 150 % pour une grande. Mesurez d'abord votre planche, puis choisissez la taille.",
    'You may also photocopy a pattern for your own use. The patterns are printed on one side only, so you can carefully cut along the inner margin if you prefer.':
        'Vous pouvez aussi photocopier un modèle pour votre usage personnel. Les modèles sont imprimés au recto seulement, vous pouvez donc les découper avec soin le long de la marge intérieure si vous préférez.',
    'Contents':
        'Sommaire',
    'How to use this book':
        'Comment utiliser ce livre',
    'Part 1: Beginner guide':
        'Partie 1\xa0: Guide du débutant',
    'What you need':
        'Le matériel',
    'Safety first':
        "La sécurité d'abord",
    'Choosing your wood':
        'Bien choisir son bois',
    'Preparing the surface':
        'Préparer la surface',
    'Transferring a pattern':
        'Transférer un modèle',
    'Heat, speed and pressure':
        'Chaleur, vitesse et pression',
    'Six techniques to master':
        'Six techniques à maîtriser',
    'Building tone: light to dark':
        'Construire les valeurs\xa0: du clair au foncé',
    'Your first burn, step by step':
        'Votre première pyrogravure, pas à pas',
    'Fixing mistakes':
        'Corriger les erreurs',
    'Finishing and sealing':
        'Finition et protection',
    'Part 2: Practice pages':
        "Partie 2\xa0: Pages d'exercices",
    'Part 3: The patterns':
        'Partie 3\xa0: Les modèles',
    'Patterns 1 to {0}, each with its Burn Guide':
        'Modèles 1 à {0}, chacun avec son guide de gravure',
    'Index of all patterns':
        'Index de tous les modèles',
    'This book is made for people who have never held a wood burning pen, and for those who want to get better. It has three parts:':
        "Ce livre est fait pour celles et ceux qui n'ont jamais tenu un pyrograveur, et pour ceux qui veulent progresser. Il comporte trois parties\xa0:",
    '<b>Part 1, the beginner guide</b>, explains tools, wood, safety, transferring and the six techniques you need. Read it once before you start; come back to it any time.':
        '<b>La partie 1, le guide du débutant</b>, explique le matériel, le bois, la sécurité, le transfert et les six techniques dont vous avez besoin. Lisez-la une fois avant de commencer et revenez-y quand vous voulez.',
    '<b>Part 2, practice pages</b>, are drills you transfer to scrap wood to learn control and tone.':
        "<b>La partie 2, les pages d'exercices</b>, propose des exercices à transférer sur des chutes de bois pour apprendre le contrôle et les valeurs.",
    '<b>Part 3, {0} patterns</b>, each marked Easy, Medium or Advanced with dots. Every pattern has its own <b>Burn Guide</b> on the facing page: time, wood size, which tips to use, step-by-step instructions, a pro tip, and space for your own notes and heat settings.':
        '<b>La partie 3, {0} modèles</b>, chacun marqué Facile, Intermédiaire ou Avancé par des points. Chaque modèle a son propre <b>guide de gravure</b> sur la page en face\xa0: durée, taille du bois, pointes à utiliser, instructions pas à pas, une astuce de pro et de la place pour vos notes et réglages de chaleur.',
    '<b>Difficulty</b>':
        '<b>Difficulté</b>',
    '<b>{0}</b>: {1}':
        '<b>{0}</b>\xa0: {1}',
    '<b>About the shading in the patterns</b>':
        '<b>À propos des ombres dans les modèles</b>',
    'The patterns are drawn the way they will be burned: dots (stippling), lines (hatching) and short strokes. You do not need to transfer every dot. Transfer the outlines and the main shadow edges, then keep the book open next to your board and copy the shading by eye.':
        "Les modèles sont dessinés comme ils seront gravés\xa0: des points (pointillé), des lignes (hachures) et de petits traits. Inutile de transférer chaque point. Transférez les contours et les principales limites d'ombre, puis gardez le livre ouvert à côté de votre planche et reproduisez les ombres à l'œil.",
    'Start here':
        'Commencez ici',
    'Burn two or three Easy patterns before you try a Medium one, even if you have some experience. Every pen, tip and piece of wood behaves a little differently, and easy patterns teach you how yours behaves.':
        "Gravez deux ou trois modèles faciles avant d'essayer un modèle intermédiaire, même si vous avez déjà un peu d'expérience. Chaque pyrograveur, chaque pointe et chaque morceau de bois réagit un peu différemment, et les modèles faciles vous apprennent comment réagissent les vôtres.",
    'Part 1 · Beginner guide':
        'Partie 1 · Guide du débutant',
    '<b>The burner</b>':
        '<b>Le pyrograveur</b>',
    'Type':
        'Type',
    'What it is':
        "Ce que c'est",
    'Good for':
        'Idéal pour',
    'Solid-point pen':
        'Pyrograveur à pointe fixe',
    'Looks like a soldering iron. Screw-in brass tips. Often one fixed heat or a simple dial.':
        'Ressemble à un fer à souder. Pointes en laiton à visser. Souvent une seule chaleur ou un réglage simple.',
    'Low-cost start, bold lines, lettering, gourds.':
        'Débuter à petit prix, traits épais, lettrage, calebasses.',
    'Wire-nib burner':
        'Pyrograveur à pointes en fil',
    'A control box with a heat dial and light pens with thin wire tips. Heats and cools in seconds.':
        'Un boîtier avec un réglage de chaleur et des stylets légers à fines pointes en fil. Chauffe et refroidit en quelques secondes.',
    'Fine detail, shading, everything in this book. Recommended.':
        'Détails fins, ombrages, tout ce qui est dans ce livre. Recommandé.',
    '<b>The tips you will use most</b>':
        '<b>Les pointes que vous utiliserez le plus</b>',
    'Tip':
        'Pointe',
    'Shape':
        'Forme',
    'Use it for':
        'Utilisation',
    'Writing / ball tip':
        "Pointe d'écriture / à bille",
    'A small round ball or loop':
        'Une petite bille ronde ou une boucle',
    'Outlines, lettering, stippling, smooth curves in any direction.':
        'Contours, lettrage, pointillé, courbes douces dans toutes les directions.',
    'Shading tip':
        "Pointe d'ombrage",
    'A flat spoon or paddle':
        'Une cuillère ou une palette plate',
    'Soft, even tone over larger areas.':
        'Ton doux et régulier sur de grandes surfaces.',
    'Skew / knife tip':
        'Pointe couteau / biseau',
    'A thin angled blade':
        'Une fine lame inclinée',
    'Crisp straight lines, fur and feather strokes, fine detail.':
        'Lignes droites nettes, traits de fourrure et de plumes, détails fins.',
    'Universal tip':
        'Pointe universelle',
    'A wedge (solid-point pens)':
        'Un coin (pyrograveurs à pointe fixe)',
    'Lines with the edge, shading with the flat side.':
        "Des lignes avec l'arête, des ombres avec le plat.",
    '<b>Other supplies</b>':
        '<b>Autres fournitures</b>',
    'Wood: basswood rounds or boards (see page %d).':
        'Bois\xa0: rondelles ou planches de tilleul (voir page %d).',
    'Sandpaper in 220 and 320 or 400 grit, and a soft brush or cloth for dust.':
        'Papier abrasif grain 220 et 320 ou 400, et un pinceau doux ou un chiffon pour la poussière.',
    "Graphite transfer paper (not carbon paper), a pencil, painter's tape and a ballpoint pen.":
        'Papier graphite de transfert (pas de papier carbone), un crayon, du ruban de masquage et un stylo à bille.',
    'A kneaded or white eraser to remove pencil lines after burning.':
        'Une gomme mie de pain ou une gomme blanche pour effacer les traits de crayon après la gravure.',
    'Needle-nose pliers to change hot tips, and a small fan or open window for ventilation.':
        'Une pince à bec fin pour changer les pointes chaudes, et un petit ventilateur ou une fenêtre ouverte pour aérer.',
    'Fine sandpaper (600 grit or finer) or a leather strop to keep tips clean.':
        'Du papier abrasif fin (grain 600 ou plus fin) ou un cuir à affûter pour garder les pointes propres.',
    'A wood burning tip reaches several hundred degrees. A few simple habits keep you safe:':
        'Une pointe de pyrogravure atteint plusieurs centaines de degrés. Quelques habitudes simples vous protègent\xa0:',
    '<b>Always use the stand.</b> Put the pen in its stand every time you stop, even for a second.':
        '<b>Utilisez toujours le support.</b> Reposez le stylet sur son support chaque fois que vous vous arrêtez, même une seconde.',
    '<b>Ventilate.</b> Work near an open window or let a small fan blow the smoke away from your face, not toward it. Take breaks.':
        "<b>Aérez.</b> Travaillez près d'une fenêtre ouverte ou laissez un petit ventilateur chasser la fumée loin de votre visage, pas vers lui. Faites des pauses.",
    '<b>Burn only natural wood.</b> Never burn painted, varnished, pressure-treated wood, MDF, particleboard or plastic. They give off harmful fumes.':
        "<b>Ne gravez que du bois naturel.</b> Ne gravez jamais de bois peint, verni ou traité, de MDF, d'aggloméré ou de plastique. Ils dégagent des fumées nocives.",
    '<b>Change tips safely.</b> Turn the unit off and use pliers. Tips stay hot for a while.':
        "<b>Changez les pointes en sécurité.</b> Éteignez l'appareil et utilisez une pince. Les pointes restent chaudes un moment.",
    '<b>Protect your table.</b> Work on a heat-resistant surface and keep paper and cloth away from the stand.':
        '<b>Protégez votre table.</b> Travaillez sur une surface résistante à la chaleur et éloignez papier et tissu du support.',
    '<b>Unplug when done</b> and store the burner out of reach of children and pets.':
        "<b>Débranchez après usage</b> et rangez l'appareil hors de portée des enfants et des animaux.",
    '<b>Watch your hand.</b> Hold the pen by the grip, not near the tip. Some pens get warm with long use: rest and let it cool.':
        "<b>Attention à votre main.</b> Tenez le stylet par la poignée, pas près de la pointe. Certains stylets chauffent à l'usage\xa0: faites une pause et laissez-le refroidir.",
    'Comfort tip':
        'Astuce confort',
    'Rest your hand on a folded paper towel while you work. It keeps sweat and skin oils off the wood, which can cause blotchy burning, and it protects your finished areas.':
        'Posez votre main sur un essuie-tout plié pendant que vous travaillez. Il protège le bois de la transpiration et du sébum, qui peuvent causer une gravure tachée, et il protège les zones déjà terminées.',
    '<b>Before every session</b>':
        '<b>Avant chaque séance</b>',
    'Window open or fan on':
        'Fenêtre ouverte ou ventilateur allumé',
    'Stand in place, cord out of the way':
        'Support en place, câble dégagé',
    'Pliers and a cleaned tip ready':
        'Pince et pointe propre à portée de main',
    'Scrap wood ready for a test burn':
        'Chute de bois prête pour un essai',
    'Tea or water out of elbow reach':
        'Thé ou eau hors de portée du coude',
    'The right wood makes burning easy. Look for wood that is light in color, smooth, with fine and even grain.':
        'Le bon bois rend la pyrogravure facile. Cherchez un bois clair, lisse, au grain fin et régulier.',
    'Wood':
        'Bois',
    'How it burns':
        'Comportement',
    'Rating for beginners':
        'Note pour débutants',
    'Basswood (linden)':
        'Tilleul',
    'Soft, pale, very even grain. Burns smooth and predictable. Rounds with bark are easy to find.':
        'Tendre, clair, grain très régulier. Se grave de façon douce et prévisible. Les rondelles avec écorce se trouvent facilement.',
    '5 of 5: best choice':
        '5 sur 5\xa0: le meilleur choix',
    'Birch plywood':
        'Contreplaqué de bouleau',
    'Pale and smooth, cheap, good for practice. The thin top layer can burn through if you press hard.':
        "Clair et lisse, bon marché, parfait pour s'exercer. La fine couche de surface peut brûler si vous appuyez fort.",
    '4 of 5: great for practice':
        "4 sur 5\xa0: idéal pour s'exercer",
    'Poplar':
        'Peuplier',
    'Light and fairly even, but may have green or grey streaks.':
        'Clair et assez régulier, mais peut avoir des veines vertes ou grises.',
    '3 of 5: good':
        '3 sur 5\xa0: bien',
    'Maple':
        'Érable',
    'Hard and very pale. Needs more heat and patience, gives crisp detail.':
        'Dur et très clair. Demande plus de chaleur et de patience, donne des détails nets.',
    '3 of 5: for later':
        '3 sur 5\xa0: pour plus tard',
    'Pine':
        'Pin',
    'Soft and hard rings side by side and sticky resin. Lines wander and smoke.':
        'Cernes tendres et durs côte à côte et résine collante. Les lignes dévient et ça fume.',
    '1 of 5: avoid at first':
        '1 sur 5\xa0: à éviter au début',
    'Oak, ash':
        'Chêne, frêne',
    'Open grain with deep pores. Fine lines skip.':
        'Grain ouvert aux pores profonds. Les lignes fines sautent.',
    '<b>Other surfaces you can burn</b>':
        '<b>Autres surfaces à graver</b>',
    'Cork coasters, natural leather (vegetable-tanned only), dried gourds, unfinished wooden spoons and cutting boards (burn on the back, not the cutting side), and thick watercolor paper.':
        'Sous-verres en liège, cuir naturel (tanné végétal uniquement), calebasses séchées, cuillères et planches à découper en bois brut (gravez le dos, pas la face de coupe), et papier aquarelle épais.',
    'Choosing a board':
        'Choisir une planche',
    "Hold the board flat to a window and look across it. Pick one without dark streaks, cracks or knots in the area where your design will go. Check the size you need on each pattern's Burn Guide.":
        'Tenez la planche à plat face à une fenêtre et regardez-la en rasant. Choisissez-en une sans veines foncées, fissures ni nœuds là où ira votre motif. La taille nécessaire est indiquée dans le guide de gravure de chaque modèle.',
    '<b>Where to find wood</b>':
        '<b>Où trouver du bois</b>',
    'Craft stores and online shops sell basswood rounds ("live edge" slices with bark) and smooth basswood boards in many sizes. Hardware stores sell birch plywood: ask for a cabinet grade with a smooth face. Buy a few extra small pieces for testing.':
        'Les magasins de loisirs créatifs et les boutiques en ligne vendent des rondelles de tilleul (tranches avec écorce) et des planches de tilleul lisses de toutes tailles. Les magasins de bricolage vendent du contreplaqué de bouleau\xa0: demandez une qualité ébénisterie à face lisse. Achetez quelques petites pièces en plus pour vos essais.',
    'Smooth wood is the secret to clean lines. On rough wood the tip catches and skips.':
        'Un bois lisse est le secret de lignes nettes. Sur un bois rugueux, la pointe accroche et saute.',
    '<b>Sand with the grain</b> using 220 grit on a sanding block. Use light, even strokes.':
        '<b>Poncez dans le sens du fil</b> au grain 220 sur une cale. Faites des passages légers et réguliers.',
    '<b>Finish with 320 or 400 grit</b> until the surface feels silky.':
        "<b>Finissez au grain 320 ou 400</b> jusqu'à ce que la surface soit soyeuse.",
    '<b>Optional, for the smoothest surface:</b> wipe the board with a damp cloth, let it dry, and sand lightly again. This removes fibers that would stand up later.':
        '<b>En option, pour une surface parfaite\xa0:</b> passez un chiffon humide sur la planche, laissez sécher et poncez à nouveau légèrement. Cela retire les fibres qui se relèveraient plus tard.',
    '<b>Remove all dust</b> with a soft brush or a dry cloth.':
        '<b>Enlevez toute la poussière</b> avec un pinceau doux ou un chiffon sec.',
    '<b>Check under side light.</b> Hold a lamp low to the side. Scratches and bumps cast shadows: sand them out now.':
        '<b>Vérifiez en lumière rasante.</b> Tenez une lampe basse sur le côté. Rayures et bosses font des ombres\xa0: poncez-les maintenant.',
    '<b>Test on the back.</b> Burn a few lines on the back or the edge to feel how this piece of wood reacts.':
        '<b>Faites un essai au dos.</b> Gravez quelques lignes au dos ou sur la tranche pour sentir comment réagit ce morceau de bois.',
    'Plan the placement':
        "Prévoir l'emplacement",
    'Lay a paper copy of the pattern on the board before transferring. Move it around until it sits well, away from knots and cracks, and with room for a hanging hole or a name if you want one.':
        "Posez une copie papier du modèle sur la planche avant de transférer. Déplacez-la jusqu'à ce qu'elle soit bien placée, loin des nœuds et des fissures, avec de la place pour un trou d'accroche ou un prénom si vous le souhaitez.",
    '<b>Keep it clean</b>':
        '<b>Restez propre</b>',
    'Wash your hands before you start, and avoid hand cream. Graphite smudges can be lifted with a kneaded eraser before burning; once burned over, they stay. Store prepared boards flat in a dry place.':
        "Lavez-vous les mains avant de commencer et évitez la crème pour les mains. Les traces de graphite s'enlèvent à la gomme mie de pain avant la gravure\xa0; une fois gravées, elles restent. Rangez les planches préparées à plat, au sec.",
    'You only need to transfer <b>outlines and the main shadow edges</b>. Shading is added by eye.':
        "Il suffit de transférer <b>les contours et les principales limites d'ombre</b>. Les ombres s'ajoutent à l'œil.",
    'tape: hinge on top':
        'ruban\xa0: charnière en haut',
    'pattern (face up)':
        'modèle (face visible)',
    'graphite paper':
        'papier graphite',
    'wood (sanded)':
        'bois (poncé)',
    '<b>Method 1: graphite transfer paper</b> (easiest)':
        '<b>Méthode 1\xa0: papier graphite</b> (la plus simple)',
    'Tape the pattern to the board along the top edge only, so it works like a hinge.':
        "Fixez le modèle sur la planche avec du ruban uniquement le long du bord supérieur, pour qu'il fasse charnière.",
    'Slide graphite paper, dark side down, under the pattern.':
        'Glissez le papier graphite, face foncée vers le bas, sous le modèle.',
    'Trace the lines with a ballpoint pen and light pressure. Lift a corner now and then to check.':
        'Repassez les lignes au stylo à bille en appuyant légèrement. Soulevez un coin de temps en temps pour vérifier.',
    '<b>Method 2: pencil rub-on</b> (no special paper)':
        '<b>Méthode 2\xa0: crayon frotté</b> (sans papier spécial)',
    'Turn the printed pattern over and cover the back of the lines with a soft pencil (2B to 6B).':
        'Retournez le modèle imprimé et couvrez le dos des lignes avec un crayon tendre (2B à 6B).',
    'Tape it face up on the board and trace the lines. The graphite on the back transfers to the wood.':
        'Fixez-le face visible sur la planche et repassez les lignes. Le graphite du dos se dépose sur le bois.',
    '<b>Method 3: heat transfer</b> (for solid-point pens)':
        '<b>Méthode 3\xa0: transfert à chaud</b> (pour pyrograveurs à pointe fixe)',
    'Print a <b>mirrored</b> copy on a laser printer (inkjet does not work). Tape it face down and rub it with a transfer tip at low heat; the toner melts onto the wood. Practice on scrap first.':
        "Imprimez une copie <b>en miroir</b> sur une imprimante laser (le jet d'encre ne fonctionne pas). Fixez-la face contre le bois et frottez avec une pointe de transfert à basse chaleur\xa0; le toner fond sur le bois. Entraînez-vous d'abord sur une chute.",
    'Avoid carbon paper':
        'Évitez le papier carbone',
    'Office carbon paper leaves waxy ink that does not erase and can bleed into the wood when heated. Use graphite paper and erase leftover lines after burning.':
        "Le papier carbone de bureau laisse une encre cireuse qui ne s'efface pas et peut pénétrer le bois à la chaleur. Utilisez du papier graphite et effacez les lignes restantes après la gravure.",
    'Which method?':
        'Quelle méthode\xa0?',
    'Best when':
        'Idéale quand',
    'Graphite paper':
        'Papier graphite',
    'You are starting out, or the wood is light in color. Fast and clean.':
        'Vous débutez, ou le bois est clair. Rapide et propre.',
    'Pencil rub-on':
        'Crayon frotté',
    'You have no transfer paper, or the pattern is small.':
        "Vous n'avez pas de papier de transfert, ou le modèle est petit.",
    'Heat transfer':
        'Transfert à chaud',
    'You use a solid-point pen and want very precise lines.':
        'Vous utilisez un pyrograveur à pointe fixe et voulez des lignes très précises.',
    'How dark a mark gets depends on three things. Learn to control them and you can burn anything:':
        "L'intensité d'une marque dépend de trois choses. Apprenez à les contrôler et vous pourrez tout graver\xa0:",
    '<b>Heat:</b> higher heat burns darker, but too much heat makes halos and rough lines.':
        '<b>Chaleur\xa0:</b> plus de chaleur donne plus foncé, mais trop de chaleur crée des auréoles et des lignes irrégulières.',
    '<b>Speed:</b> moving slowly burns darker, moving quickly burns lighter. Speed is your main control.':
        "<b>Vitesse\xa0:</b> lentement, c'est plus foncé\xa0; vite, c'est plus clair. La vitesse est votre principal réglage.",
    '<b>Pressure:</b> press lightly, like writing with a soft pencil. Let the heat do the work. Pressing hard digs grooves and bends wire tips.':
        '<b>Pression\xa0:</b> appuyez légèrement, comme avec un crayon tendre. Laissez la chaleur travailler. Appuyer fort creuse des sillons et tord les pointes en fil.',
    '<b>Starting settings</b> (wire-nib burner with a 1 to 10 dial)':
        '<b>Réglages de départ</b> (pyrograveur à pointes en fil, molette de 1 à 10)',
    'Goal':
        'Objectif',
    'Heat':
        'Chaleur',
    'Speed':
        'Vitesse',
    'Very light tone':
        'Ton très clair',
    '2 to 3':
        '2 à 3',
    'Fast':
        'Rapide',
    'Light to medium shading':
        'Ombre claire à moyenne',
    '3 to 5':
        '3 à 5',
    'Medium':
        'Moyenne',
    'Outlines':
        'Contours',
    '4 to 6':
        '4 à 6',
    'Steady':
        'Régulière',
    'Writing tip':
        "Pointe d'écriture",
    'Dark accents':
        'Accents foncés',
    '6 to 7':
        '6 à 7',
    'Slow':
        'Lente',
    'Writing or shading tip':
        "Pointe d'écriture ou d'ombrage",
    'Fine fur and feather strokes':
        'Traits fins de fourrure et de plumes',
    'Quick flicks':
        'Petits coups rapides',
    'Skew tip':
        'Pointe couteau',
    "Every burner, tip and board is different, so these are only starting points. Test on scrap from the same board and write your best settings in the <b>Burn notes</b> on each pattern's guide page.":
        'Chaque appareil, chaque pointe et chaque planche est différent\xa0: ce ne sont que des points de départ. Faites un essai sur une chute de la même planche et notez vos meilleurs réglages dans les <b>notes de gravure</b> du guide de chaque modèle.',
    'Layers beat heat':
        'Des couches plutôt que de la chaleur',
    'For a dark area, make several light passes instead of one hot, slow pass. Layers give a smooth, rich tone. One hot pass gives a scorched, uneven patch that is hard to fix.':
        "Pour une zone foncée, faites plusieurs passages légers plutôt qu'un seul passage chaud et lent. Les couches donnent un ton doux et riche. Un passage trop chaud laisse une tache brûlée et inégale, difficile à corriger.",
    'Every pattern in this book is made from these six marks. The light-to-dark swatches show how each one builds tone.':
        'Chaque modèle de ce livre est composé de ces six marques. Les échantillons du clair au foncé montrent comment chacune construit les valeurs.',
    'Line work':
        'Le trait',
    'Thin, medium and bold lines. Vary the weight: bold for outer edges, thin for details.':
        "Lignes fines, moyennes et épaisses. Variez l'épaisseur\xa0: épaisse pour les contours extérieurs, fine pour les détails.",
    'Stippling':
        'Pointillé',
    'Dots made by touching and lifting the writing tip. More dots, closer together, make darker tones. Great for skies and soft shadows.':
        "Des points faits en posant et en levant la pointe d'écriture. Plus de points, plus serrés, donnent des tons plus foncés. Parfait pour les ciels et les ombres douces.",
    'Hatching':
        'Hachures',
    'Parallel lines. Closer lines give darker tones. Follow the shape of the object.':
        "Des lignes parallèles. Plus elles sont serrées, plus le ton est foncé. Suivez la forme de l'objet.",
    'Crosshatching':
        'Hachures croisées',
    'A second layer of lines crossing the first. Used for the deepest shadows.':
        'Une seconde couche de lignes qui croise la première. Pour les ombres les plus profondes.',
    'Pull strokes':
        'Traits tirés',
    'Short strokes that start dark and flick out light. Lift the pen while still moving. For fur, feathers, grass and hair.':
        "De petits traits qui commencent foncés et finissent clairs. Levez le stylet en continuant le mouvement. Pour la fourrure, les plumes, l'herbe et les cheveux.",
    'Scumbling':
        'Petits cercles',
    'Tiny overlapping circles. Gives a soft, rough texture for stone, bark, seeds and backgrounds.':
        "De minuscules cercles qui se chevauchent. Donne une texture douce et rugueuse pour la pierre, l'écorce, les graines et les fonds.",
    '<b>{0}</b>':
        '<b>{0}</b>',
    'A burn looks three-dimensional when it has a full range of tones: bare-wood highlights, soft middle tones and a few deep darks. A <b>value scale</b> is your map:':
        'Une pyrogravure semble en relief quand elle a toute la gamme des valeurs\xa0: des lumières en bois nu, des tons moyens doux et quelques noirs profonds. Une <b>échelle de valeurs</b> est votre carte\xa0:',
    'white':
        'blanc',
    'light':
        'clair',
    'medium':
        'moyen',
    'dark':
        'foncé',
    'darkest':
        'très foncé',
    '<b>Decide where the light comes from</b> before you start (usually the top left). Shadows fall on the opposite side.':
        "<b>Décidez d'où vient la lumière</b> avant de commencer (en général d'en haut à gauche). Les ombres tombent du côté opposé.",
    '<b>Save the highlights.</b> Bare wood is your brightest white. Once it is burned, it cannot be made lighter, so leave highlights untouched from the start.':
        '<b>Préservez les lumières.</b> Le bois nu est votre blanc le plus lumineux. Une fois gravé, il ne peut plus être éclairci\xa0: laissez les lumières intactes dès le départ.',
    '<b>Build up slowly.</b> Shade the whole shadow area with one light layer, then add a second layer to the darker part, and a third only to the darkest part.':
        "<b>Montez progressivement.</b> Ombrez toute la zone d'ombre avec une couche légère, ajoutez une deuxième couche sur la partie plus foncée, et une troisième seulement sur la plus foncée.",
    '<b>Blend the edges.</b> Finish each shaded area with a lighter, faster pass where it meets a lighter area, so there are no hard steps.':
        '<b>Fondez les bords.</b> Terminez chaque zone ombrée par un passage plus léger et plus rapide là où elle rejoint une zone claire, pour éviter les marches nettes.',
    '<b>Step back.</b> Look at your piece from two meters away every 20 minutes. Tone is easier to judge from a distance.':
        '<b>Prenez du recul.</b> Regardez votre pièce à deux mètres de distance toutes les 20 minutes. Les valeurs se jugent mieux de loin.',
    'Squint test':
        'Le test des yeux plissés',
    'Half-close your eyes and compare your board to the pattern. Squinting hides the detail and shows only light and dark, so you will quickly see which areas need another layer.':
        "Plissez les yeux et comparez votre planche au modèle. Plisser les yeux cache les détails et ne montre que le clair et le foncé\xa0: vous verrez vite quelles zones ont besoin d'une couche de plus.",
    'We suggest the <b>Monarch on Milkweed</b> (pattern 5) as a first project. Plan about an hour.':
        'Comme premier projet, nous vous conseillons le <b>Monarque sur asclépiade</b> (modèle 5). Comptez environ une heure.',
    '<b>Prepare.</b> Sand a small basswood round and remove the dust. Open a window.':
        '<b>Préparez.</b> Poncez une petite rondelle de tilleul et enlevez la poussière. Ouvrez une fenêtre.',
    '<b>Transfer</b> the outline with graphite paper. Erase any smudges with a kneaded eraser.':
        '<b>Transférez</b> le contour avec du papier graphite. Effacez les traces avec une gomme mie de pain.',
    '<b>Warm up.</b> Fit the writing tip, set the heat to about 4 and burn a few lines and dots on scrap or on the back.':
        "<b>Échauffez-vous.</b> Montez la pointe d'écriture, réglez la chaleur vers 4 et gravez quelques lignes et points sur une chute ou au dos.",
    '<b>Hold the pen like a pencil</b>, a little further back than usual. Rest your hand on a paper towel.':
        "<b>Tenez le stylet comme un crayon</b>, un peu plus en arrière que d'habitude. Posez votre main sur un essuie-tout.",
    '<b>Burn the outlines.</b> Start moving before the tip touches the wood and keep moving as you lift it, like a plane landing and taking off. This avoids dark dots at the start and end of each line.':
        '<b>Gravez les contours.</b> Commencez à bouger avant que la pointe touche le bois et continuez en la levant, comme un avion qui atterrit et décolle. Cela évite les points foncés au début et à la fin de chaque ligne.',
    '<b>Turn the board, not your hand.</b> Always pull the pen toward you in a comfortable direction.':
        '<b>Tournez la planche, pas votre main.</b> Tirez toujours le stylet vers vous dans une direction confortable.',
    '<b>Burn with the grain when you can.</b> Going across the grain the tip bumps over hard rings; slow down a little there.':
        "<b>Gravez dans le sens du fil quand c'est possible.</b> En travers du fil, la pointe bute sur les cernes durs\xa0; ralentissez un peu à ces endroits.",
    '<b>Add shading</b> with the shading tip at low heat, close to the body, fading out toward the wing edges.':
        "<b>Ajoutez les ombres</b> avec la pointe d'ombrage à basse chaleur, près du corps, en dégradé vers le bord des ailes.",
    '<b>Clean the tip</b> every few minutes: let it cool a moment and wipe it on fine sandpaper or a leather strop. A dirty tip burns unevenly.':
        '<b>Nettoyez la pointe</b> toutes les quelques minutes\xa0: laissez-la refroidir un instant et essuyez-la sur du papier abrasif fin ou un cuir. Une pointe sale grave de façon inégale.',
    '<b>Let it cool, erase</b> the leftover pencil lines and admire your first burn!':
        '<b>Laissez refroidir, effacez</b> les derniers traits de crayon et admirez votre première pyrogravure\xa0!',
    'Wrong: tip stopped on the wood, leaving dark blobs at both ends':
        "Faux\xa0: la pointe s'est arrêtée sur le bois, laissant des taches aux deux bouts",
    'Right: moving while touching down and lifting, leaving clean tapered ends':
        'Juste\xa0: se poser et se lever en mouvement, pour des extrémités nettes et effilées',
    'Everyone makes mistakes. Most of them can be fixed or hidden:':
        'Tout le monde fait des erreurs. La plupart peuvent être corrigées ou cachées\xa0:',
    'Problem':
        'Problème',
    'Why it happens':
        'Pourquoi',
    'How to fix it':
        'Comment corriger',
    'Dark dots at the start or end of lines':
        'Points foncés au début ou à la fin des lignes',
    'The tip rested on the wood before moving or after stopping.':
        "La pointe est restée sur le bois avant de partir ou après l'arrêt.",
    'Touch down and lift off while moving. Practice on scrap.':
        'Posez et levez la pointe en mouvement. Entraînez-vous sur une chute.',
    'Line is too dark or wide':
        'Ligne trop foncée ou trop large',
    'Heat too high or moving too slowly.':
        'Chaleur trop élevée ou mouvement trop lent.',
    'Scrape lightly with a craft knife blade held flat, then sand with fine paper.':
        'Grattez légèrement avec une lame de cutter tenue à plat, puis poncez au papier fin.',
    'Line is uneven or shaky':
        'Ligne irrégulière ou tremblante',
    'Wrist too stiff, or going against a hard grain ring.':
        'Poignet trop raide, ou passage sur un cerne dur.',
    'Move from the elbow, turn the board, slow down across the grain.':
        'Bougez à partir du coude, tournez la planche, ralentissez en travers du fil.',
    'Shading is blotchy':
        'Ombre tachée',
    'Too much heat, dirty tip, or hand oils on the wood.':
        'Trop de chaleur, pointe sale ou sébum sur le bois.',
    'Lower the heat, clean the tip and add more light layers.':
        'Baissez la chaleur, nettoyez la pointe et ajoutez des couches légères.',
    'Halo of brown around a line':
        "Auréole brune autour d'une ligne",
    'Heat too high for this wood.':
        'Chaleur trop élevée pour ce bois.',
    'Turn the heat down. Light halos sand away.':
        'Baissez la chaleur. Les auréoles légères partent au ponçage.',
    'Pencil lines will not erase':
        "Les traits de crayon ne s'effacent pas",
    'Graphite was pressed in or burned over.':
        'Le graphite a été enfoncé ou gravé par-dessus.',
    'Use a kneaded eraser, then sand very lightly with 400 grit.':
        'Utilisez une gomme mie de pain, puis poncez très légèrement au grain 400.',
    'Wire tip bends or stops heating':
        'La pointe en fil se tord ou ne chauffe plus',
    'Pressing too hard, or the tip is loose.':
        'Pression trop forte, ou pointe desserrée.',
    'Press lightly. Check the screw contacts and replace worn tips.':
        'Appuyez légèrement. Vérifiez les vis de contact et remplacez les pointes usées.',
    "When it can't be fixed":
        'Quand on ne peut pas corriger',
    'Change the design instead. A dark spot can become a shadow, a leaf, a knot in the wood or a few extra stars. Nobody but you knows what the pattern looked like.':
        "Modifiez plutôt le dessin. Une tache foncée peut devenir une ombre, une feuille, un nœud du bois ou quelques étoiles de plus. Personne d'autre que vous ne sait à quoi ressemblait le modèle.",
    'A finish protects your work and makes the burned tones look richer.':
        'Une finition protège votre travail et rend les tons gravés plus riches.',
    '<b>Erase</b> any transfer lines and sand the unburned areas very lightly with 400 grit. Brush off the dust.':
        '<b>Effacez</b> les traits de transfert et poncez très légèrement les zones non gravées au grain 400. Enlevez la poussière.',
    '<b>Optional color:</b> add watercolor, watercolor pencils or thinned acrylics now, before sealing.':
        "<b>Couleur en option\xa0:</b> ajoutez maintenant de l'aquarelle, des crayons aquarellables ou de l'acrylique diluée, avant la protection.",
    '<b>Seal</b> with one of the finishes below. Test on scrap first: some finishes darken the wood.':
        "<b>Protégez</b> avec l'une des finitions ci-dessous. Faites d'abord un essai\xa0: certaines finitions foncent le bois.",
    '<b>Add a hanger</b> on the back (a sawtooth hanger or a drilled hole with a ribbon) once it is dry.':
        '<b>Ajoutez une attache</b> au dos (une attache dentelée ou un trou percé avec un ruban) une fois sec.',
    'Finish':
        'Finition',
    'Look':
        'Aspect',
    'Best for':
        'Idéale pour',
    'Clear matte or satin spray':
        'Vernis en bombe mat ou satiné',
    'Natural, does not yellow much':
        'Naturel, jaunit peu',
    'Wall art, plaques, ornaments. Use thin coats.':
        'Tableaux, plaques, décorations. En couches fines.',
    'Danish oil or tung oil':
        'Huile danoise ou huile de tung',
    'Warm, deepens the wood color':
        'Chaleureux, fonce la couleur du bois',
    'Boards, boxes, rustic pieces.':
        'Planches, boîtes, pièces rustiques.',
    'Beeswax or furniture wax':
        "Cire d'abeille ou cire pour meubles",
    'Soft, natural sheen':
        'Éclat doux et naturel',
    'Spoons and items that are handled often.':
        'Cuillères et objets souvent manipulés.',
    'Spar urethane':
        'Vernis marin',
    'Glossy, very tough':
        'Brillant, très résistant',
    'Outdoor signs.':
        "Panneaux d'extérieur.",
    '<b>Gift ideas</b>':
        '<b>Idées de cadeaux</b>',
    'House signs with a family name (see the frame patterns), coasters, recipe boards, keepsake boxes, Christmas ornaments on small rounds, pet memorial plaques, bookmarks on thin veneer, and personalized wedding or birth signs.':
        "Plaques de porte avec un nom de famille (voir les modèles de cadres), sous-verres, planches à recettes, boîtes à souvenirs, décorations de Noël sur petites rondelles, plaques en souvenir d'un animal, marque-pages en placage fin, et plaques personnalisées de mariage ou de naissance.",
    '<b>Caring for burned pieces</b>':
        '<b>Entretenir les pièces gravées</b>',
    'Keep finished pieces out of strong direct sunlight: over the years, sun fades burned tones and yellows the wood. Dust with a soft dry cloth. Burned kitchen items should be hand-washed and oiled now and then, never put in the dishwasher.':
        "Gardez les pièces finies à l'abri du soleil direct\xa0: au fil des années, le soleil fait pâlir les tons gravés et jaunir le bois. Dépoussiérez avec un chiffon doux et sec. Les ustensiles de cuisine gravés se lavent à la main et se huilent de temps en temps, jamais au lave-vaisselle.",
    'Practice: line control':
        'Exercice\xa0: maîtrise du trait',
    'Part 2 · Practice pages':
        "Partie 2 · Pages d'exercices",
    'Transfer this page to a scrap board and burn over the grey lines. Try each row at three heat settings. Aim for even lines with clean ends.':
        'Transférez cette page sur une chute de bois et gravez par-dessus les lignes grises. Essayez chaque rangée à trois réglages de chaleur. Visez des lignes régulières aux extrémités nettes.',
    'Straight lines':
        'Lignes droites',
    'Long curves':
        'Longues courbes',
    'Waves':
        'Vagues',
    'Zigzag':
        'Zigzag',
    'Loops':
        'Boucles',
    'Circles':
        'Cercles',
    'Dots in a row':
        'Points alignés',
    'Short flicks':
        'Petits coups',
    'Spirals':
        'Spirales',
    'Practice: tones and textures':
        'Exercice\xa0: valeurs et textures',
    'Transfer the boxes to scrap wood. Fill each value scale from white to darkest using only the technique named. Compare them: which one gives you the smoothest steps?':
        'Transférez les cases sur une chute de bois. Remplissez chaque échelle de valeurs du blanc au plus foncé avec la seule technique indiquée. Comparez\xa0: laquelle donne les paliers les plus réguliers\xa0?',
    'Shading tip (smooth)':
        "Pointe d'ombrage (lisse)",
    'TEXTURE SAMPLER':
        'ÉCHANTILLONS DE TEXTURES',
    'Fur (pull strokes)':
        'Fourrure (traits tirés)',
    'Feathers':
        'Plumes',
    'Tree bark':
        'Écorce',
    'Stone (scumbling)':
        'Pierre (petits cercles)',
    'Water':
        'Eau',
    'Grass':
        'Herbe',
    'PATTERN {0} OF {1}  ·  BURN GUIDE':
        'MODÈLE {0} SUR {1}  ·  GUIDE DE GRAVURE',
    'TIME':
        'DURÉE',
    'BOARD SIZE':
        'TAILLE DE LA PLANCHE',
    'TIPS':
        'POINTES',
    'TECHNIQUES':
        'TECHNIQUES',
    'Step by step':
        'Pas à pas',
    'Pro tip for this pattern':
        'Astuce de pro pour ce modèle',
    'MY BURN NOTES':
        'MES NOTES DE GRAVURE',
    'Date':
        'Date',
    'Board size':
        'Taille',
    'Tips used':
        'Pointes',
    'Heat: light':
        'Chaleur\xa0: clair',
    'medium / dark':
        'moyen / foncé',
    'Time spent':
        'Temps passé',
    'Gift for':
        'Cadeau pour',
    'page {0}':
        'page {0}',
    'Thank you':
        'Merci',
    'We hope this book helps you create pieces you are proud of, and gifts people will keep for years.':
        "Nous espérons que ce livre vous aidera à créer des pièces dont vous serez fier, et des cadeaux que l'on gardera longtemps.",
    'If it helped you, please consider leaving an honest review. Reviews help other beginners find the right book, and your feedback shapes the next edition.':
        "S'il vous a été utile, pensez à laisser un avis sincère. Les avis aident d'autres débutants à trouver le bon livre, et vos retours façonnent la prochaine édition.",
    'Happy burning!':
        'Bonne pyrogravure\xa0!',
    'Scan the code with your phone camera to download every pattern in this book, plus the bonus designs, as a printable PDF.':
        "Scannez le code avec l'appareil photo de votre téléphone pour télécharger tous les modèles de ce livre, ainsi que les motifs bonus, en PDF à imprimer.",
    'Copyright © {0}{1}. All rights reserved.':
        'Copyright © {0}{1}. Tous droits réservés.',
    'You may trace, transfer and burn the patterns in this book for personal projects and for gifts, and you may sell items you burned yourself by hand. You may not copy, share or sell the patterns themselves, in print or digital form.':
        'Vous pouvez décalquer, transférer et graver les modèles de ce livre pour des projets personnels et des cadeaux, et vendre les objets que vous avez gravés vous-même à la main. Vous ne pouvez pas copier, partager ni vendre les modèles eux-mêmes, sous forme imprimée ou numérique.',
    '<b>Safety notice.</b> Wood burning uses tools that get extremely hot and produces smoke. Always follow the instructions that came with your tool, work in a ventilated area and keep tools away from children. The author is not responsible for any injury or damage that results from the use of the information in this book.':
        "<b>Avertissement de sécurité.</b> La pyrogravure utilise des outils très chauds et produit de la fumée. Suivez toujours les instructions de votre appareil, travaillez dans un endroit aéré et gardez les outils hors de portée des enfants. L'auteur ne saurait être tenu responsable des blessures ou dommages résultant de l'utilisation des informations de ce livre.",
    '<b>Bonus:</b> the download also includes extra designs that are not printed in this book.':
        '<b>Bonus\xa0:</b> le téléchargement contient aussi des motifs supplémentaires qui ne sont pas imprimés dans ce livre.',
    'Notes':
        'Notes',
    '{0}: printable patterns':
        '{0}\xa0: modèles à imprimer',
    'Bonus':
        'Bonus',
    '{0}{1}. {2}  ·  {3}  ·  personal use only':
        '{0}{1}. {2}  ·  {3}  ·  usage personnel uniquement',
    'Digital version + {0} bonus designs':
        'Version numérique + {0} motifs bonus',
    'Scan this code to get the digital version of every pattern in this book, plus {0} bonus designs.':
        'Scannez ce code pour obtenir la version numérique de tous les modèles de ce livre, plus {0} motifs bonus.',
    '<b>Scan here for the digital version and the {0} bonus designs:</b>':
        '<b>Scannez ici pour la version numérique et les {0} motifs bonus\xa0:</b>',
    '<b>The QR code for the digital version and the bonus designs is on the last page of this book (page {0}).</b>':
        '<b>Le QR code pour la version numérique et les motifs bonus se trouve à la dernière page de ce livre (page {0}).</b>',
}

# copyright page and two download codes
STRINGS.update({
    'Copyright and use':
        'Droits d’auteur et utilisation',
    'You may trace, transfer and burn the patterns in this book for personal projects and for gifts, and you may sell items you burned yourself by hand. You may not copy, share, sell or give away the patterns or the digital files, in print or digital form.':
        'Vous pouvez décalquer, transférer et pyrograver les modèles de ce livre pour vos projets personnels et vos cadeaux, et vous pouvez vendre les objets que vous avez pyrogravés vous-même à la main. Vous ne pouvez pas copier, partager, vendre ou donner les modèles ni les fichiers numériques, sous forme imprimée ou numérique.',
    'Every pattern in this book is also available as a <b>printable PDF</b>, plus {0} bonus designs that are not printed in this book. Print a pattern at any size, as many times as you like, and keep this book whole. <b>The download codes are on the last page of this book (page {1}).</b>':
        'Chaque modèle de ce livre existe aussi en <b>PDF à imprimer</b>, avec {0} motifs bonus qui ne sont pas imprimés dans ce livre. Imprimez un modèle à la taille voulue, autant de fois que vous le souhaitez, et gardez ce livre intact. <b>Les codes de téléchargement se trouvent à la dernière page de ce livre (page\xa0{1}).</b>',
    'Scan a code with your phone camera to download every pattern in this book, plus {0} bonus designs. If the main download does not work, use the backup download.':
        'Scannez un code avec l’appareil photo de votre téléphone pour télécharger tous les modèles de ce livre, plus {0} motifs bonus. Si le téléchargement principal ne fonctionne pas, utilisez le téléchargement de secours.',
    'Main download':
        'Téléchargement principal',
    'Backup download':
        'Téléchargement de secours',
})
