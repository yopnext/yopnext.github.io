#!/usr/bin/env python3
"""Images de l'aide « Monter dans un véhicule (3D) », prises par le robot de YopNext (variables YOPD, YOPD_BIN et SORTIE : voir outils/guide_bases/recettes.py).

    python3 photos.py jeu               -> guides/img/monter_1..2.jpg (en français) et la vignette du projet en ligne
    python3 photos.py noeuds [langue…]  -> guides/img/monter/<langue>/*.png"""
import json, os, sys
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '../guide_bases'))
import recettes as R
from recettes import N, robot
sys.path.insert(0, os.path.join(os.environ['YOPD'], 'outils_essai/monter'))
import creer_essai_monter as g
RACINE = os.path.join(ICI, '../..')
GUIDES = os.path.join(RACINE, 'guides/img')
M = {'fr': ('Chevalier', 'Voiture', 'En route !'), 'en': ('Knight', 'Car', 'All aboard!'), 'es': ('Caballero', 'Coche', '¡En marcha!'), 'de': ('Ritter', 'Auto', 'Los geht’s!'), 'it': ('Cavaliere', 'Auto', 'Si parte!'),
     'pt': ('Cavaleiro', 'Carro', 'Partiu!'), 'ru': ('Рыцарь', 'Машина', 'Поехали!'), 'id': ('Ksatria', 'Mobil', 'Berangkat!'), 'tr': ('Şövalye', 'Araba', 'Yola çıkıyoruz!'), 'zh': ('骑士', '汽车', '出发！'),
     'ja': ('騎士', '車', '出発！'), 'ar': ('الفارس', 'السيارة', 'لننطلق!'), 'fa': ('شوالیه', 'ماشین', 'بزن بریم!')}


def noeuds(l='fr'):
    return {'monte': [N(1, 'Quand on monte / descend (3D)', 2, objet=1, choix=0), N(2, 'Petit message', texte=M[l][2])],
            'toucher': [N(1, 'Au clic sur un objet', 2, objet=1), N(2, 'Monter / descendre (3D)', objet=0, objet2=1, choix=3)]}


def photo(l, nom, ecran):
    p = g.projet()
    s = p['scenes'][0]
    s['objets'] = [dict(s['objets'][0], nom=M[l][0]), dict(s['objets'][1], nom=M[l][1])]
    s['noeuds'] = [dict(n, x=n['x'] + 260, y=n['y'] + 50) for n in noeuds(l)[nom]]
    s['reglages'].pop('suivi', None)
    cas = 'pm_%s_%s' % (l, nom)
    r = robot.lancer(R.BIN, R.SORTIE, cas, ['photo_noeuds', 'photos', 'fenetre=2200x900', 'gestes=0', 'langue=' + l], lambda b: robot.ecrire(b, json.dumps(p, ensure_ascii=False), g.fichiers()), ecran=ecran)
    im = Image.open(os.path.join(R.SORTIE, 'cas', cas, 'noeuds.png')).convert('RGB').crop((0, 64, 2200, 900))
    fond, px = im.getpixel((2180, 820)), im.load()
    plein = [(x, y) for x in range(200, 2200, 2) for y in range(0, 836, 2) if sum(abs(a - b) for a, b in zip(px[x, y], fond)) > 40]
    xs, ys = [x for x, _ in plein], [y for _, y in plein]
    f = os.path.join(GUIDES, 'monter', l, nom + '.png')
    os.makedirs(os.path.dirname(f), exist_ok=True)
    im.crop((min(xs) - 30, max(0, min(ys) - 30), min(2200, max(xs) + 30), max(ys) + 30)).quantize(128, dither=0).save(f, optimize=True)
    return l, nom, r[0], [x for x in r[1] if x.startswith('❌')]


def jeu():
    def scene(k):
        p = g.projet()
        s = p['scenes'][0]
        o = s['objets']
        o[3] = g.g.forme('Sol', 'forme_cube', (0, 0.0, 0), (300, 0.01, 300), '#7FA06A', 0)   # de l'herbe bien visible
        o[4] = g.g.forme('Piste', 'forme_cube', (0, 0.006, -5), (7, 0.01, 90), '#6B7078', 0)
        if k == 'a':    # le chevalier à côté du camion, de dos
            o[0].update(x=-5.6, z=28.3, angle=20.0)
            s['noeuds'] = []
        else:           # assis sur la moto, vu de côté
            o[2].update(x=0.0, z=0.0, angle=90.0)
            o[1].update(x=-3.5, z=5.5, angle=60.0)
            s['noeuds'] = [g.noeud(1, 'Au démarrage', 2), g.noeud(2, 'Monter / descendre (3D)', objet=0, objet2=2, choix=3)]
            s['reglages'] = {'ciel': '#9CC9EE'}
            s['vue'] = dict(s['vue'], x=0.0, z=0.0, tour=150.0, hauteur=12.0, distance=7.0)
        return json.dumps(p, ensure_ascii=False)
    with ThreadPoolExecutor(2) as e:
        print(list(e.map(lambda t: robot.lancer(R.BIN, R.SORTIE, 'pm_' + t[1], ['photos', 'photo1=2.5', 'gestes=0', 'fenetre=1920x1164'], lambda b: robot.ecrire(b, scene(t[1]), g.fichiers()), ecran=90 + t[0])[0], enumerate('ab'))))
    for k, sortie in (('a', 'monter_1.jpg'), ('b', 'monter_2.jpg')):
        im = Image.open(os.path.join(R.SORTIE, 'cas/pm_%s/jeu1.png' % k)).convert('RGB').crop((0, 84, 1920, 1164))
        im.resize((1000, 562), Image.LANCZOS).save(os.path.join(GUIDES, sortie), quality=86, optimize=True)
    im.resize((640, 360), Image.LANCZOS).save(os.path.join(RACINE, 'enligne/essai_monter-1-hd.png'), optimize=True)


if __name__ == '__main__':
    if sys.argv[1] == 'jeu':
        jeu()
    else:
        with ThreadPoolExecutor(4) as e:
            for r in e.map(lambda t: photo(t[1][0], t[1][1], 100 + t[0]), enumerate((l, n) for l in (sys.argv[2:] or R.LANGUES) for n in noeuds())):
                print(*r, flush=True)
