#!/usr/bin/env python3
"""Images de l'aide « Une onde de choc », prises par le robot de YopNext (variables YOPD, YOPD_BIN et SORTIE : voir outils/guide_bases/recettes.py).

    python3 photos.py jeu               -> guides/img/onde_1.jpg (2D), onde_2.jpg (3D) et la vignette du projet en ligne
    python3 photos.py noeuds [langue…]  -> guides/img/onde/<langue>/onde.png"""
import json, os, sys, zipfile
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '../guide_bases'))
import recettes as R
from recettes import N, obj, robot
RACINE = os.path.join(ICI, '../..')
GUIDES = os.path.join(RACINE, 'guides/img')
M = {'fr': 'Vaisseau', 'en': 'Ship', 'es': 'Nave', 'de': 'Schiff', 'it': 'Nave', 'pt': 'Nave', 'ru': 'Корабль', 'id': 'Kapal', 'tr': 'Gemi', 'zh': '飞船', 'ja': '宇宙船', 'ar': 'السفينة', 'fa': 'سفینه'}


def projet():
    f = sorted(x for x in os.listdir(os.path.join(RACINE, 'enligne')) if x.startswith('essai_onde-') and x.endswith('.zip'))[-1]
    z = zipfile.ZipFile(os.path.join(RACINE, 'enligne', f))
    return json.loads(z.read('projet.json')), {n[7:]: z.read(n) for n in z.namelist() if n.startswith('assets/')}


def photo(l, ecran):
    p, fichiers = projet()
    p['scenes'] = p['scenes'][:1]
    s = p['scenes'][0]
    s['objets'] = [obj(M[l], 'forme_rond', 0, 0, teinte='#3B2F55')]
    s['noeuds'] = [N(1, 'Au clic sur un objet', 2, objet=0), N(2, 'Onde de choc', objet=0, choix=2, texte='5', texte2='1.5')]
    for n in s['noeuds']:
        n.update(x=n['x'] + 260, y=n['y'] + 50)
    p['variables'] = []
    cas = 'po_' + l
    r = robot.lancer(R.BIN, R.SORTIE, cas, ['photo_noeuds', 'photos', 'fenetre=2200x900', 'gestes=0', 'langue=' + l], lambda b: robot.ecrire(b, json.dumps(p, ensure_ascii=False), fichiers), ecran=ecran)
    im = Image.open(os.path.join(R.SORTIE, 'cas', cas, 'noeuds.png')).convert('RGB').crop((0, 64, 2200, 900))
    fond, px = im.getpixel((2180, 820)), im.load()
    plein = [(x, y) for x in range(200, 2200, 2) for y in range(0, 836, 2) if sum(abs(a - b) for a, b in zip(px[x, y], fond)) > 40]
    xs, ys = [x for x, _ in plein], [y for _, y in plein]
    f = os.path.join(GUIDES, 'onde', l, 'onde.png')
    os.makedirs(os.path.dirname(f), exist_ok=True)
    im.crop((min(xs) - 30, max(0, min(ys) - 30), min(2200, max(xs) + 30), max(ys) + 30)).quantize(128, dither=0).save(f, optimize=True)
    return l, r[0], [x for x in r[1] if x.startswith('❌')]


def jeu(t):
    k, instant, ecran = t
    p, fichiers = projet()
    p['scenes'] = [p['scenes'][k]]
    p['depart'] = p['scene'] = 0
    s = p['scenes'][0]
    p.setdefault('affichage', {})['qualite'] = 3      # (ordinateur lent : « Automatique » descendrait en Basse, sans onde)
    if k == 0:       # le vaisseau attend, sans bouton ni consigne ; une grosse onde toutes les 2,6 s
        for o in s['objets']:
            if o['nom'] in ('Onde', 'Énorme', 'Vers la 3D', 'Consigne'):
                o['x'] = 400.0
        navire, comete = [[o['nom'] for o in s['objets']].index(n) for n in ('Vaisseau', 'Comète')]
        s['noeuds'] = [N(1, 'Toutes les', 2, valeur=2.6), N(2, 'Onde de choc', objet=navire, choix=3, texte='5', texte2='1.6'),
                       N(3, 'Au démarrage', 4), N(4, 'Suivre le parcours', objet=comete, choix=1, texte='route', texte2='5')]
    else:
        for n in s['noeuds']:
            if n['type'] == 'Bouton appuyé':
                n['type'] = 'Quand on reçoit'
        s['noeuds'] = [n for n in s['noeuds'] if n['type'] != 'Quand on reçoit' and not n.get('choix') == 3]
        for n in s['noeuds']:
            if n['type'] == 'Onde de choc':
                n['choix'] = 2
    cas = 'po_jeu%d' % (k + 1)
    r = robot.lancer(R.BIN, R.SORTIE, cas, ['photos', 'photo1=%s' % instant, 'gestes=0', 'fenetre=1920x1164', 'joueur=3,7'], lambda b: robot.ecrire(b, json.dumps(p, ensure_ascii=False), fichiers), ecran=ecran)
    print(k + 1, r[0], [x for x in r[1] if x.startswith('❌')])
    im = Image.open(os.path.join(R.SORTIE, 'cas', cas, 'jeu1.png')).convert('RGB').crop((0, 84, 1920, 1164))
    im.resize((1000, 562), Image.LANCZOS).save(os.path.join(GUIDES, 'onde_%d.jpg' % (k + 1)), quality=86, optimize=True)
    if k == 0:
        im.resize((640, 360), Image.LANCZOS).save(os.path.join(RACINE, 'enligne/essai_onde-3-hd.png'), optimize=True)


if __name__ == '__main__':
    with ThreadPoolExecutor(3) as e:
        if sys.argv[1] == 'jeu':
            list(e.map(jeu, [(0, 3.3, 160), (1, 3.9, 161)]))
        else:
            for r in e.map(lambda t: photo(t[1], 162 + t[0]), enumerate(sys.argv[2:] or R.LANGUES)):
                print(*r, flush=True)
