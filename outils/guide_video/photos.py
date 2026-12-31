#!/usr/bin/env python3
"""Images de l'aide « La vidéo » (YopNext) : les nœuds, pris par le robot de YopNext (variables YOPD, YOPD_BIN et SORTIE de outils/guide_bases/recettes.py).
Les captures de l'éditeur et du jeu (video_1..2.jpg) viennent de outils/photos_appli.py.

    python3 photos.py noeuds [langue…]  -> guides/img/video/<langue>/<nom>.png"""
import os, sys
from concurrent.futures import ThreadPoolExecutor
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '../guide_bases'))
import recettes as R
from recettes import N, obj


def noeuds(langue='fr'):
    video, bouton, passer = obj('intro', 'video', 0, 1), obj('btn1', 'ui_bouton', 0, -3, texte='btn1'), obj('btn2', 'ui_bouton', 5, -3, texte='btn2')
    return {
        'intro': ([video], [N(1, 'Quand la vidéo est finie', 2, objet=0), N(2, 'Aller à la scène', choix=1)]),
        'passer': ([video, passer], [N(1, 'Au clic sur un objet', 2, objet=1), N(2, 'Aller à la scène', choix=1)]),
        'boutons': ([video, bouton, passer], [N(1, 'Au clic sur un objet', 2, objet=1), N(2, 'Jouer la vidéo', objet=0, choix=0),
                                              N(3, 'Au clic sur un objet', 4, objet=2, x=20, y=170), N(4, 'Mettre la vidéo en pause', objet=0, x=250, y=170)]),
    }


if __name__ == '__main__':
    R.recettes, R.IMAGES = lambda l: {k: v + ({}, [], [], {}) for k, v in noeuds(l).items()}, os.path.join(ICI, '../../guides/img/video')
    travail = [(l, n) for l in (sys.argv[2:] or R.LANGUES) for n in noeuds()]
    with ThreadPoolExecutor(4) as e:
        for r in e.map(lambda t: R.photo(t[1][0], t[1][1], 130 + t[0]), enumerate(travail)):
            print(r, flush=True)
