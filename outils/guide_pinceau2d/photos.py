#!/usr/bin/env python3
"""Photos de l'aide « Peindre un décor (2D) » : les projets d'essai des versions 312, 315 et 326, l'application pour ordinateur, de vrais touchers (xdotool), en français.
    YOPD_BIN=<dossier bin compilé> python3 outils/guide_pinceau2d/photos.py <dossier exemples_en_ligne du dépôt du moteur>     -> guides/img/pinceau2d_1..7.jpg (application 328 ou plus)"""
import json, os, shutil, subprocess, sys, time, zipfile
from PIL import Image
ICI = os.path.dirname(os.path.abspath(__file__))
BASE, E = '/tmp/pinceau2d', '78'
AJOUTER = ('attend', 6, 'clic', 145, 367, 'attend', 1, 'clic', 60, 721, 'attend', 1, 'clic', 475, 691, 'attend', 1, 'clic', 1455, 87, 'attend', 1.5)  # + Ajouter, Outils, Pinceau de décor, Ajouter
PLANCHE, ARBRE_PL, HERBE_PL = (183, 838), (1352, 368), (901, 344, 1021, 344)  # projet 315 : la case « Planche », puis des dessins de la planche ouverte
CALQUES, SOL, ETOILE = (990, 757), (1432, 260), (1005, 838)  # projet 326 : le bouton orange, un nom de la liste, la marguerite
# Places dans la photo (1600 x 900) : le bandeau, puis les vignettes
PINCEAU, RECTANGLE, DECOR, SOLIDE, BRIQUE, PIERRE = (129, 758), (268, 758), (543, 758), (663, 758), (773, 838), (1240, 838)


P = lambda *a: subprocess.run([sys.executable, os.path.join(ICI, '..', 'piloter.py'), E, *map(str, a)], check=True)


def ouvrir(projet):
    shutil.rmtree(BASE + '/yop2d', ignore_errors=True)
    m = os.path.join(BASE, 'yop2d/maquette'); ou = os.path.join(m, 'projets/niveau'); os.makedirs(ou)
    zipfile.ZipFile(os.path.join(sys.argv[1], projet)).extractall(ou)
    json.dump({'langue': 'fr', 'langue_choisie': True, 'taille': -1, 'projet': 'niveau', 'petite_pc': True}, open(os.path.join(m, 'reglages.json'), 'w'))
    P('ouvrir', BASE, 1600, 900, 'direct')


def main():
    x = lambda *a: subprocess.run(['xdotool', *map(str, a)], env=dict(os.environ, DISPLAY=':' + E), check=True)
    ouvrir('essai_312-1.zip')
    try:
        P(*AJOUTER)
        P('clic', *PINCEAU, 'glisse', 1000, 600, 1000, 450, 'clic', *PINCEAU, 'attend', 1, 'photo', BASE + '/1.png')  # outil rangé : la vue monte, le sol se voit
        P('clic', *PIERRE, 'clic', *SOLIDE, 'clic', *RECTANGLE, 'attend', .5)
        x('mousemove', 843, 465, 'mousedown', 1)  # un mur de pierre au-dessus du trou, photographié pendant le geste
        for k in range(1, 15):
            x('mousemove', 843 + 11 * k, 465 + 6 * k); time.sleep(.05)
        P('attend', .5, 'photo', BASE + '/2.png')
        x('mouseup', 1)
        P('attend', 1, 'clic', *BRIQUE, 'clic', *DECOR, 'clic', *PINCEAU, 'clic', 595, 380, 'attend', .6, 'photo', BASE + '/3.png')  # une seule brique devient du décor
    finally:
        P('fermer')
    ouvrir('essai_315-1.zip')
    try:
        P(*AJOUTER, 'clic', *PLANCHE, 'attend', 1, 'clic', *ARBRE_PL, 'clic', 555, 365, 'attend', .6, 'photo', BASE + '/4.png')  # l'arbre pris entier, peint sur les briques
        P('glisse', *HERBE_PL, 'clic', 150, 330, 'attend', .6, 'photo', BASE + '/5.png')  # trois carreaux d'un coup
    finally:
        P('fermer')
    ouvrir('essai_326-1.zip')  # les calques « Premier plan », « Sol », « Arrière-plan »
    try:
        P(*AJOUTER, 'clic', *CALQUES, 'attend', 1, 'clic', *SOL, 'attend', .6, 'photo', BASE + '/6.png')
        P('clic', *ETOILE, 'attend', .6, 'clic', 1100, 250, 'attend', .6, 'photo', BASE + '/7.png')  # en « Objet » : le message
    finally:
        P('fermer')
    for k in 1, 2, 3, 4, 5, 6, 7:
        Image.open('%s/%d.png' % (BASE, k)).convert('RGB').save(os.path.join(ICI, '..', '..', 'guides', 'img', 'pinceau2d_%d.jpg' % k), quality=86)


main()
