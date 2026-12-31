#!/usr/bin/env python3
"""Photos de l'aide « La grille aimantée (2D) » : un petit niveau dessiné ici, l'application pour ordinateur, de vrais touchers (xdotool), en français.
    YOPD_BIN=<dossier bin compilé> python3 outils/guide_grille2d/photos.py [ouvert]     -> guides/img/grille2d_1..4.jpg
« ouvert » : laisse les photos brutes dans /tmp/grille2d."""
import json, math, os, shutil, subprocess, sys, time
from PIL import Image, ImageDraw
ICI = os.path.dirname(os.path.abspath(__file__))
BASE = '/tmp/grille2d'
E = '77'
CROIX = (598, 82)  # la croix de la fenêtre de la grille
PLUS = (450, 306)  # « Plus... »


def dessins(ou):
    os.makedirs(ou, exist_ok=True)
    def neuf(l, h, f=(0, 0, 0, 0)):
        i = Image.new('RGBA', (l * 2, h * 2), f)
        return i, ImageDraw.Draw(i)
    def range_(i, nom):
        i.resize((i.width // 2, i.height // 2), Image.LANCZOS).save(os.path.join(ou, nom + '.png'))
    i, d = neuf(1600, 900, (159, 214, 242, 255))
    for x, y, s in ((560, 150, 1.0), (1000, 110, 1.3), (1390, 220, .9)):
        for a, b, r in ((0, 0, 38), (45, -16, 46), (95, 0, 36)):
            d.ellipse([2 * (x + (a - r) * s), 2 * (y + (b - r) * s), 2 * (x + (a + r) * s), 2 * (y + (b + r) * s)], fill='white')
    d.polygon([(0, 1800)] + [(2 * x, 2 * (640 + 70 * math.sin(x / 210) + 40 * math.sin(x / 97))) for x in range(0, 1601, 8)] + [(3200, 1800)], fill='#7fbfae')
    range_(i, 'ciel')
    i, d = neuf(400, 100, '#8a5a3a')
    for k in range(8):
        d.rectangle([k * 100 + 28, 130 if k % 2 else 90, k * 100 + 68, 148 if k % 2 else 108], fill='#74482d')
    d.rectangle([0, 0, 800, 50], fill='#5fae4a'); d.rectangle([0, 0, 800, 18], fill='#86cf62'); range_(i, 'sol')
    i, d = neuf(256, 128)
    p = lambda x, y: (2 * (28 + 200 * x), 2 * (20 + 100 * y))
    d.polygon([p(0, .2), p(1, .2), p(.82, .75), p(.55, 1), p(.2, .72)], fill='#7d5136'); d.rectangle([p(0, 0), p(1, .32)], fill='#5fae4a'); d.rectangle([p(0, 0), p(1, .1)], fill='#86cf62'); range_(i, 'plateforme')
    i, d = neuf(100, 100, '#8b5a26')
    d.rectangle([20, 20, 180, 180], fill='#d39a53'); d.line([20, 180, 180, 20], fill='#8b5a26', width=20); range_(i, 'caisse')
    i, d = neuf(100, 50)
    for k in range(4):
        d.polygon([(k * 50, 100), (k * 50 + 25, 0), (k * 50 + 50, 100)], fill='#e6ebf0'); d.polygon([(k * 50 + 25, 0), (k * 50 + 50, 100), (k * 50 + 28, 100)], fill='#98a5b2')
    range_(i, 'pics')
    i, d = neuf(200, 240)
    d.rectangle([168, 240, 232, 480], fill='#7a5030')
    for x, y, r, f in ((.5, .35, .36, '#2f7a44'), (.27, .45, .24, '#2f7a44'), (.73, .45, .24, '#2f7a44'), (.42, .26, .2, '#46985a')):
        d.ellipse([400 * (x - r), 480 * y - 400 * r, 400 * (x + r), 480 * y + 400 * r], fill=f)
    range_(i, 'arbre')


def projet(ou, grille):
    def objet(nom, image, x, y, ordre=1, **plus): # x, y : le coin haut gauche, en pixels du cadre (1600 x 900)
        l, h = Image.open(os.path.join(ou, 'assets/Images', image + '.png')).size
        return dict(dict(nom=nom, modele='perso:Images/%s.png' % image, x=(x + l / 2) / 100 - 8, y=4.5 - (y + h / 2) / 100, z=0.0, angle=0.0, taille=1.0, taille0=1.0, ordre=ordre, comportement=0), **plus)
    dessins(os.path.join(ou, 'assets/Images'))
    o = [objet('Ciel', 'ciel', 0, 0, 0, bloque=True), objet('Arbre', 'arbre', 1200, 560), objet('Sol', 'sol', 400, 800), objet('Sol 2', 'sol', 1200, 800),
         objet('Plateforme', 'plateforme', 572, 480), objet('Caisse', 'caisse', 600, 700), objet('Pics', 'pics', 900, 850)]
    json.dump({'version': 2, 'nom': 'Mon niveau', 'mode': '2d', 'ecran': 'paysage', 'variables': [], 'tableaux': [], 'grille_2d': grille,
               'scenes': [{'nom': 'Niveau 1', 'mode': '2d', 'objets': o, 'variables': [], 'noeuds': [], 'cadre': {'x': 0.0, 'y': 0.0, 'hauteur': 9.0}}], 'courante': 0, 'depart': 0, 'fonctions': []},
              open(os.path.join(ou, 'projet.json'), 'w'))


def main():
    shutil.rmtree(BASE, ignore_errors=True)
    m = os.path.join(BASE, 'yop2d/maquette'); ou = os.path.join(m, 'projets/niveau'); os.makedirs(ou)
    projet(ou, '1;1;1;100;100;auto;45;1;5;0;0;0;0;0')
    json.dump({'langue': 'fr', 'langue_choisie': True, 'taille': -1, 'projet': 'niveau', 'petite_pc': True}, open(os.path.join(m, 'reglages.json'), 'w'))
    P = lambda *a: subprocess.run([sys.executable, os.path.join(ICI, '..', 'piloter.py'), E, *map(str, a)], check=True)
    P('ouvrir', BASE, 1600, 900, 'direct')
    try:
        x = lambda *a: subprocess.run(['xdotool', *map(str, a)], env=dict(os.environ, DISPLAY=':' + E), check=True)
        P('attend', 6, 'clic', 725, 590, 'clic', 920, 24, 'attend', 1, 'photo', BASE + '/1.png') # la plateforme choisie, la fenêtre ouverte
        P('clic', *CROIX, 'attend', 1)
        x('mousemove', 725, 590, 'mousedown', 1) # la plateforme au doigt, photographiée pendant le geste
        for k in range(1, 16):
            x('mousemove', 725 + 12 * k, 590 - 9 * k); time.sleep(.05)
        P('attend', .5, 'photo', BASE + '/2.png')
        for k in range(15, -1, -1):
            x('mousemove', 725 + 12 * k, 590 - 9 * k); time.sleep(.05)
        x('mouseup', 1)
        P('attend', .5, 'clic', 80, 416, 'attend', 1, 'clic', 80, 416, 'attend', 1, 'photo', BASE + '/3.png') # Dupliquer, deux fois
        P('clic', 920, 24, 'attend', 1, 'clic', *PLUS, 'attend', 1, 'photo', BASE + '/4.png')
    finally:
        P('fermer')

    for k, coupe in enumerate(((0, 0, 1230, 900), (270, 0, 1230, 900), (270, 0, 1230, 900), (0, 0, 1230, 900)), 1):
        im = Image.open('%s/%d.png' % (BASE, k)).convert('RGB').crop(coupe)
        im.save(os.path.join(ICI, '..', '..', 'guides', 'img', 'grille2d_%d.jpg' % k), quality=86)


main()
