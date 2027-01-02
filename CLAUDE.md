# YopNext — site web et fichiers en ligne (mémoire pour Claude)

Site de **YopNext** : `https://yopnext.github.io/` (GitHub Pages, branche `main`). Créé le 29/12/2026 : avant, ces pages étaient dans
`zinzin66/Yop2d-web`, dossier `yopd/` (l'historique et les notes d'avant sont dans le CLAUDE.md de ce dépôt-là ; il garde le site de Yop2D, un AUTRE logiciel).
Le code du moteur est dans un dépôt privé. YopNext s'est appelé « YopD » jusqu'à l'essai 287.

## L'utilisateur
- Ne programme pas : expliquer simplement, en français, sans jargon. Travaille sur tablette Android avec GitHub dans le navigateur.
- Les changements passent par une demande de fusion vers `main` qu'il valide avec « Merge » ; le site est à jour 1 à 2 minutes après.
- AUCUNE adresse, aucun nom de fichier public avec « yopd » ou « yop2d » ici (sa décision).

## Les dossiers
- `index.html` (anglais, à la racine ; envoie un visiteur vers sa langue), `<langue>/` : accueil, `noeuds.html`, `recherche.html` ; `guides/<langue>/<aide>.html` ;
  `en/index.html` renvoie vers la racine. 13 langues : fr en es de it pt ru id tr zh ja ar fa. TOUT EST FABRIQUÉ, ne pas modifier à la main :
  `python3 outils/generer_site.py [clone du moteur]` (écrit aussi sitemap.xml, llms.txt, llms-full.txt, confidentialite.html), puis `python3 outils/verifier_liens.py`.
- `enligne/` : LU PAR L'APPLICATION (à partir de la version 289) : `projets.json` + zips et vignettes, `modules.json` + `modules/`. Mode d'emploi : `enligne/LISEZMOI.md`.
  NE JAMAIS déplacer ni renommer ce dossier : les applications installées le lisent. Module changé : `python3 outils/generer_modules.py`.
- `outils/` : textes (`accueil.py`, `guide_*/<langue>.py`, `themes.py`, `confidentialite.py`, `noeuds/`, `recherche/`) et générateurs.
- `img/` : logo, petit logo de la barre, icône. `guides/img/` : images des aides.

## Règles
- NOUVEAU PROJET EN LIGNE : zip + vignette 640 x 360 + entrée dans `enligne/projets.json` (nom, thème, description en 13 langues, `categorie`, `essai_min`), puis `generer_site.py`.
  01/01/2027 : jeu « Space 2 » (`space2`, essai_min 311, 1er de la liste ; fabriqué par `outils_essai/space2/` du dépôt du moteur, qui écrit lui-même son `textes.json` : NE PAS le passer dans `traduire_exemples.py` ; 12 langues PAS RELUES) ;
  astuce qui renvoie vers lui dans l'aide `portrait` (13 langues, hors fr / en PAS RELUES). Un zip trop lourd ne s'ouvre pas chez tout le monde : l'application abandonne un téléchargement au bout de 60 secondes (Space 2 : 13 Mo).
- NOUVELLE AIDE : `outils/guide_<nom>/` (13 langues + codes.py), GUIDES de generer_site.py, un thème de themes.py ; contrôle `outils/verifier_guides.py <langue> <clone>`.
- NOUVEAU NŒUD DU MOTEUR : une ligne dans les 13 fichiers `outils/noeuds/<langue>.txt`. NOUVEAU RÉGLAGE : `outils/generer_reglages.py <clone>`.
  (Avant generer_site.py : `python3 outils/generer_noeuds.py <clone>`, sinon le nouveau nœud est dit « n'existe plus ».) 29/12/2026, version 293 : « Ouvrir un lien » (nœud, mini fiche `bases#ouvrir-lien`, idée `ouvrir-lien`), couleurs des cartes, « Style » du Novel.
  29/12/2026, version 294 : aide « Parents, enfants et groupes » (`parents`, `outils/guide_parents/`, 13 langues, hors fr / en PAS RELUES ; 2 photos du robot du moteur, en français : `parents_1.jpg`, `parents_2.jpg`), idée `parents` de la recherche. À PUBLIER (fusionner) seulement quand la 294 est dans les Releases.
  30/12/2026, version 303 : aide « Un décor en parallaxe » (`parallaxe`, `outils/guide_parallaxe/`, 13 langues, hors fr / en PAS RELUES ; 2 photos du robot du moteur, en français), réglages « Flou » et « Défilement » (aide `objet`, fiches de la recherche),
  projet en ligne `essai_parallaxe` (essai_min 303, fabriqué par `outils_essai/essai_parallaxe/` du dépôt du moteur). À PUBLIER (fusionner) seulement quand la 303 est dans les Releases. Un curseur dont le titre est « Flou : %1 » dans le moteur s'écrit `{N:Flou : %1}` : la page montre « Flou ».
  31/12/2026, version 306 : la page « Tous les nœuds » (et llms-full.txt) est rangée comme le nouveau menu « Ajouter un nœud » : 13 familles et leurs sous-titres, lus dans `MenuNoeudsYop.inl` du dépôt privé par `outils/noeuds/lire_code.py`
  (un nœud sans sous-titre arrête le script). À fusionner quand la 306 est dans les Releases.
  30/12/2026 : 3 AIDES NEUVES, 13 langues (hors fr / en PAS RELUES), même demande de fusion que la 304 : `terrain` (Terrain 3D), `tableaux` (Tableaux de données) et `video`. Captures de l'éditeur : `outils/photos_appli.py` (vrais touchers dans un
  écran virtuel, xdotool) ; nœuds : `photos.py` de `guide_tableaux` (recettes jouées par le robot) et de `guide_video`. Idée `terrain-3d` dans « Je veux faire… », idées `tableau` et `video` reliées. À CHANGER : l'aide vidéo quand la vidéo marchera sur PC ou en 3D
  (A71 d'URGENCES.md du dépôt privé) ; l'aide terrain quand la zone existera en 3D.
  30/12/2026, version 304 : aides scene (hauteur de la caméra), lumieres (force d'une lampe), interface et novel (« Remplit le bouton »), pc et retouche (clic droit = gomme), nœud « Force de la lampe (3D) » et les 4 nœuds du pantin physique
  (300 et 302), 13 langues, hors fr / en PAS RELUES. À fusionner quand la 304 est dans les Releases. Après un nouveau nœud : `generer_noeuds.py <clone>` d'abord, puis `generer_site.py <clone>`.
  30/12/2026, version 305 : 2 projets en ligne du chat « buggy » : `buggy_atelier` (essai_min 305, `outils_essai/buggy/creer_jeu_buggy.py` du dépôt du moteur ; ses langues viennent de `textes_jeu.py`) et `liaisons` (essai_min 301,
  `creer_liaisons.py`), 13 langues, hors fr / en PAS RELUES : NE PAS les passer dans `traduire_exemples.py`. À fusionner quand la 305 est dans les Releases.
  31/12/2026 : aide « Le pantin physique » (`pantin`, `outils/guide_pantin/`, 13 langues, hors fr / en PAS RELUES). Images du robot du moteur : `photos.py` du même dossier (outil en français ; exemple et nœuds par langue). Idée `pantin-physique` de la recherche.
  À COMPLÉTER si le moteur gagne des modèles tout prêts (voiture, poupée, pont) ou une nouvelle liaison.
  31/12/2026, version 307 : aide « Zone à plusieurs points » (`zone-points`, `outils/guide_zone_points/`, 13 langues, hors fr / en PAS RELUES) : dessiner, les 3 sortes, changer la forme, « Quand se touchent », bouton « Voir ce qui bloque » (`#voir`).
  4 photos du robot du moteur, en français (`zone_points_0`, `_2`, `_3`, `_4.jpg` = `zonepoints_0`, `2`, `3`, `4.png` du cas `zone_points_tablette`). Idée `zone-points` de la recherche. À fusionner quand la 307 est dans les Releases.
  « Créer un corps » et « Atelier personnage » n'existent plus dans « + Ajouter » (même chose que Pantin) : ne pas les citer.
  31/12/2026, versions 308 et 309 : aide « Créer un parcours » (`parcours`, `outils/guide_parcours/`, 13 langues, hors fr / en PAS RELUES), nœud « Suivre le parcours » mis à jour dans la page des nœuds, idée `parcours` de la recherche.
  5 photos du robot du moteur, en français (`parcours_1` à `_5.jpg` = `parcours_1`, `2`, `3`, `5`, `6.png` du cas `parcours_tablette`). Section `#autre-scene` (Assets › Parcours) = version 309 : à fusionner quand la 309 est dans les Releases.
  31/12/2026, version 310 : aide « La grille aimantée (2D) » (`grille-2d`, `outils/guide_grille2d/`, 13 langues, hors fr / en PAS RELUES), lien depuis l'aide `grille` (3D), idée `grille-2d` de la recherche. 4 photos en français par `photos.py` du même dossier
  (petit niveau dessiné par le script, vrais touchers). À fusionner quand la 310 est dans les Releases.
  01/01/2027, version 314 : aide « Peindre un décor (2D) » (`pinceau-2d`, `outils/guide_pinceau2d/`, 13 langues, hors fr / en PAS RELUES) : pinceau, rectangle, gomme, Décor / Solide / Objet, « Tout changer ». 3 photos en français par `photos.py` du même dossier
  (projet `essai_312-1.zip` du dépôt du moteur, vrais touchers ; il faut xdotool). Lien depuis `grille-2d`, idée `pinceau-2d` de la recherche. COMPLÉTÉE le 01/01/2027 pour la version 315 :
  section `#planche` (planche d'images), bandeau qu'on déplace et agrandit, et l'astuce demandée par l'utilisateur : Décor / Solide / Objet compte pour les PROCHAINES images peintes. 5 photos (projets `essai_312-1.zip` et `essai_315-1.zip`).
  À fusionner quand la 315 est dans les Releases.
  `{N:Tout changer (%1)}` montre « Tout changer ».
  31/12/2026, version 311 : aide « scripts », section 7 : plusieurs doigts (`finger_x(2)`, `finger_y(2)`, `finger_down(2)`, `touch_count`, `self.finger`), exemple `doigts` de codes.py et 3 lignes du tableau des ordres (13 langues, hors fr / en PAS RELUES). À fusionner quand la 311 est dans les Releases.
  01/01/2027, version 318 : 2 AIDES NEUVES, 13 langues (hors fr / en PAS RELUES) : `vaisseau` (Faire une moto volante (3D) : conduire, réglages, turbo, « Commander le véhicule ») et `course` (Faire une course (3D) : circuit, adversaires, place, tours, arrivée, hors piste).
  Images des deux par `outils/guide_course/photos.py` (robot du moteur ; nœuds par langue). Aides complétées : `voiture` (« Reculer avec », `#noeuds`), `interface` (`#bords` : « Collé au bord »), `comportement` ; 4 nœuds des véhicules, 7 fiches de réglages, idées `vaisseau` et `course`.
  Jeu en ligne « Motos du désert » (`motos_desert`, essai_min 318, fabriqué par `outils_essai/motos/creer_motos.py` du dépôt du moteur, qui met lui-même son `textes.json` : NE PAS le passer dans `traduire_exemples.py`).
  01/01/2027, version 319 : aide « Monter dans un véhicule (3D) » (`monter`, `outils/guide_monter/`, 13 langues, hors fr / en PAS RELUES ; images par `photos.py` du même dossier, robot du moteur), liens depuis `voiture`, `vaisseau` et `interface`, 3 nœuds,
  4 fiches de réglages, idée `monter-vehicule`, projet en ligne `essai_monter` (essai_min 319, `outils_essai/monter/` du dépôt du moteur puis `traduire_exemples.py`). À fusionner quand la 319 est dans les Releases.
  01/01/2027, version 320 : aide « Ennemis qui contournent les murs (2D) » (`contourner`, `outils/guide_contourner/`, 13 langues, hors fr / en PAS RELUES ; images par `photos.py` du même dossier), aide `comportement` complétée (patrouille), nœud « Poursuivre », 2 fiches de
  réglages, idée `contourner`, projet en ligne `essai_contourner` (essai_min 320 ; c'est `essai_320-1.zip` du dépôt du moteur avec un autre nom, puis `traduire_exemples.py`). À fusionner quand la 320 est dans les Releases. À COMPLÉTER quand les ennemis contourneront aussi en 3D.
  02/01/2027, version 321 : aide « Une onde de choc » (`onde`, `outils/guide_onde/`, 13 langues, hors fr / en PAS RELUES ; images par `photos.py` du même dossier, nœuds par langue), nœud « Onde de choc », idée `onde-choc` de la recherche, projet en ligne `essai_onde`
  (« Le vaisseau sombre », essai_min 321 ; c'est `essai_321-2.zip` du dépôt du moteur avec un autre nom, puis `traduire_exemples.py`). À fusionner quand la 321 est dans les Releases. À COMPLÉTER quand l'outil Particules aura « Étirer », « Turbulence », « Se déchire ».
  02/01/2027, version 323 : aide `particules` complétée (section `#allure` : Étirer, Turbulence, Se déchire, « Bouger » ; 14 modèles ; « Reste derrière l'objet » en 3D ; 13 langues, hors fr / en PAS RELUES ; les 6 photos viennent du robot du moteur, cas
  `particules_outil_tablette` et `_3d_tablette`), aide `onde` (modèle « Fumée noire »), idée `fumee` reliée, projet en ligne `essai_onde` version 3 (essai_min 323, = `essai_323-1.zip` du dépôt du moteur). À fusionner quand la 323 est dans les Releases.
  02/01/2027, versions 324 à 328 : aide `pinceau-2d` mise à jour (section `#calques`, planche refaite : toucher = tenir, glisser = une zone, « Garder dans le bandeau » ; 13 langues, hors fr / en PAS RELUES), 7 photos refaites par `photos.py` (projets 312, 315, 326).
  DEMANDE DE L'UTILISATEUR : dire EN GRAND que ce qu'on peint en « Objet » ne va pas dans le calque (2 encadrés). À CHANGER si YopNext range un jour les objets peints dans le calque. À fusionner quand la 328 est dans les Releases.
- NOUVEAU SIGNAL de statistiques : `outils/confidentialite.py` (fr et en).
- Les traductions autres que fr / en sont de Claude, PAS RELUES par des humains.
- STABLE (30/12/2026, décision de l'utilisateur) : dire que YopNext est stable et permet déjà des jeux complets, qu'il s'enrichit régulièrement (note sous les boutons de l'accueil, TELECHARGER de accueil.py ; STATUT de llms.py ; README.md) ; ne plus écrire « il peut rester des défauts ».
- JAMAIS « version de test », « en test », « essai N », « testeurs » ni « bêta » (01/01/2027, décision de l'utilisateur : c'est faux et ça fait fuir) : dire « YopNext », « version 314 ». Google Play n'est pas une finalité : YopNext se télécharge sur son site, ne pas présenter ça comme un manque ; ne jamais présenter le téléphone comme une limite.

- Scripts dans les aides (`guide_scripts`, `guide_noeud_script`) : le français garde ses noms, les 12 autres langues montrent des noms anglais (CODES_EN et ORDRES_EN de codes.py). Nouveau morceau de script = sa version dans CODES_EN.
- « Night Tower » (`night_tower`, essai_min 281) : fabriqué par `outils_essai/tour_defense/` du dépôt du moteur (branche `zinzin/serene-ritchie-7863jl`), ses 13 langues viennent de son propre `textes.py` : NE PAS le passer dans
  `traduire_exemples.py`. « Essai mini-jeu » (`essai_mini_jeu`, essai_min 280) : `outils/guide_novel/exemple.py`. Avant de mettre un jeu en ligne, comparer ses nœuds avec la version PUBLIÉE, pas avec la dernière fabriquée.

- PHOTOS DES AIDES (29/12/2026) : plus aucune ne montre « YopD ». Fenêtre Réglages et menus Outils / Projet, par langue : `photo_reglages.py`, `photos_menus.py`. Les autres : l'application pour ordinateur pilotée avec de vrais
  touchers par `outils/piloter.py` (ouvrir, clic, glisse, photo), dans la langue de la photo d'avant (accueil, comportement, scène : anglais ; le reste : français).

## Référencement et IA (29/12/2026)
- `outils/faq.py` : titre et description de l'accueil pour les moteurs de recherche, FAQ (11 questions, 13 langues ; aussi en données schema.org). `outils/comparatif.py` : « YopNext face aux autres moteurs » (01/01/2027, 13 langues, hors fr / en PAS RELU ; aussi dans les llms). `outils/llms.py` : faits (STATUT), comment répondre (REPONDRE)
  -> `llms.txt` et `llms-full.txt`. UN FAIT CHANGE (sortie sur Google Play, prix, nouvel appareil, export AAB) = faq.py, comparatif.py, STATUT de llms.py, README.md.
- Bing, Yandex, Seznam, Naver : prévenus tout seuls après chaque « Merge » (`.github/workflows/indexnow.yml` + le fichier `<clé>.txt` de la racine, à ne pas supprimer).
- Google : propriété à ajouter une fois par l'utilisateur dans Search Console (`https://yopnext.github.io/`, vérification par fichier HTML : `google*.html` à la racine), puis envoyer `sitemap.xml`.
  `BingSiteAuth.xml` : même chose pour Bing Webmaster. Ne pas supprimer ces fichiers.

- 01/01/2027 : le GRAND TITRE de l'accueil dit ce qu'on fait (« créez vos jeux 2D et 3D sans programmer », NOUVEAU de accueil.py, 13 langues, hors fr / en PAS RELU) ; la phrase dessous garde « le nouveau moteur de Yop2D ».
- 02/01/2027, version 322 : aide `objet`, section `#souris` (une souris branchée à un appareil Android ; 13 langues, hors fr / en PAS RELUES), idée `souris` de la recherche. À fusionner quand la 322 est dans les Releases.
- DATES (`<lastmod>`) de sitemap.xml : calculées par generer_site.py, gardées dans `outils/dates_pages.json` ; une page change de date seulement si son contenu change (pas le menu). CONFLIT DE FUSION (deux chats en même temps, vu le 01/01/2027) sur sitemap.xml ou ce fichier : fusionner `origin/main`, garder l'une des versions, relancer generer_site.py.
- PAGES POUR DÉBUTANTS (ce que cherche quelqu'un qui ne connaît pas YopNext) : liste DEBUTANTS de generer_site.py, adresse dans la langue de la page, carte 🎮 sur l'accueil des langues qui l'ont. 1re : `fr/creer-jeu-android-sans-programmer.html`
  (`outils/page_premier_jeu/` : fr.py, projet.json = le jeu fabriqué en suivant la page, photos.py). FRANÇAIS SEULEMENT : traduire (12 langues, adresse traduite, photos par langue) APRÈS la validation de l'utilisateur, puis l'ajouter à llms.py.
  Prévues ensuite : jeu 3D sur tablette, visual novel, page « Nouveautés ».

## Publier une version
Releases de CE dépôt : Android = `YopNext.apk`, « latest », étiquette `yopnext-<numéro>`, titre « YopNext <numéro> » ; Windows = `YopNext-Windows.zip`, « pre-release »,
étiquette `yopnext-windows-<numéro>`, titre « YopNext Windows <numéro> ». Une NOUVELLE Release par version (remplacer un fichier remet son compteur à zéro). Les boutons du
site lisent le numéro dans le titre ou l'étiquette ; bouton caché si le fichier n'existe pas.
PLUS SIMPLE, ce que préfère l'utilisateur (29/12/2026) : garder les deux mêmes Releases, changer seulement le titre (« YopNext 291 ») et remplacer le fichier (même nom). Ça marche : le site prend le plus grand numéro entre
le titre et l'étiquette, l'étiquette reste donc `yopnext-290`. Seul défaut : le compteur de téléchargements repart à zéro. Ne pas lui redemander de créer une nouvelle étiquette à chaque version.
