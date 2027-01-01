#!/usr/bin/env python3
"""Images de l'aide « Ennemis qui contournent les murs », prises par le robot de YopNext (variables YOPD, YOPD_BIN et SORTIE : voir outils/guide_bases/recettes.py).

    python3 photos.py jeu               -> guides/img/contourner_1.jpg et la vignette du projet en ligne
    python3 photos.py noeuds [langue…]  -> guides/img/contourner/<langue>/poursuivre.png
contourner_2.jpg (fenêtre « Comportement ») : contourner_3.png du cas « contourner_cartes » du robot, recadrée (0, 50, 960, 620)."""
import json, os, sys, zipfile
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '../guide_bases'))
import recettes as R
from recettes import N, obj, robot
RACINE = os.path.join(ICI, '../..')
GUIDES = os.path.join(RACINE, 'guides/img')
M = {'fr': ('Ennemi', 'Héros'), 'en': ('Enemy', 'Hero'), 'es': ('Enemigo', 'Héroe'), 'de': ('Gegner', 'Held'), 'it': ('Nemico', 'Eroe'), 'pt': ('Inimigo', 'Herói'), 'ru': ('Враг', 'Герой'),
     'id': ('Musuh', 'Pahlawan'), 'tr': ('Düşman', 'Kahraman'), 'zh': ('敌人', '主角'), 'ja': ('敵', '主人公'), 'ar': ('العدو', 'البطل'), 'fa': ('دشمن', 'قهرمان')}


def donjon():
    f = sorted(x for x in os.listdir(os.path.join(RACINE, 'enligne')) if x.startswith('essai_contourner-') and x.endswith('.zip'))[-1]
    return json.loads(zipfile.ZipFile(os.path.join(RACINE, 'enligne', f)).read('projet.json'))


def photo(l, ecran):
    p = donjon()
    s = p['scenes'][0]
    s['objets'] = [obj(M[l][0], 'forme_rond', -4, 0, teinte='#D8382B', comportement=4), obj(M[l][1], 'forme_rond', 4, 0, teinte='#2F7FD6', comportement=4)]
    s['noeuds'] = [N(1, 'Au démarrage', 2), N(2, 'Poursuivre', objet=0, objet2=1, valeur=2.0, reglages={'mur': 'contourne'})]
    for n in s['noeuds']:
        n.update(x=n['x'] + 260, y=n['y'] + 50)
    p['variables'] = []
    cas = 'pc_' + l
    r = robot.lancer(R.BIN, R.SORTIE, cas, ['photo_noeuds', 'photos', 'fenetre=2200x900', 'gestes=0', 'langue=' + l], lambda b: robot.ecrire(b, json.dumps(p, ensure_ascii=False)), ecran=ecran)
    im = Image.open(os.path.join(R.SORTIE, 'cas', cas, 'noeuds.png')).convert('RGB').crop((0, 64, 2200, 900))
    fond, px = im.getpixel((2180, 820)), im.load()
    plein = [(x, y) for x in range(200, 2200, 2) for y in range(0, 836, 2) if sum(abs(a - b) for a, b in zip(px[x, y], fond)) > 40]
    xs, ys = [x for x, _ in plein], [y for _, y in plein]
    f = os.path.join(GUIDES, 'contourner', l, 'poursuivre.png')
    os.makedirs(os.path.dirname(f), exist_ok=True)
    im.crop((min(xs) - 30, max(0, min(ys) - 30), min(2200, max(xs) + 30), max(ys) + 30)).quantize(128, dither=0).save(f, optimize=True)
    return l, r[0], [x for x in r[1] if x.startswith('❌')]


def jeu():
    p = donjon()
    o = p['scenes'][0]['objets']
    for x in o:      # ni joystick, ni bouton, ni consigne : on ne voit que le donjon ; le héros attend à gauche
        if x['nom'] in ('Joystick', 'Bouton', 'Consigne'):
            x['x'] = 400.0
            x.pop('fixe', None)
    r = robot.lancer(R.BIN, R.SORTIE, 'pc_jeu', ['photos', 'photo1=5.0', 'gestes=0', 'fenetre=1920x1164'], lambda b: robot.ecrire(b, json.dumps(p, ensure_ascii=False)), ecran=150)
    print(r[0])
    im = Image.open(os.path.join(R.SORTIE, 'cas/pc_jeu/jeu1.png')).convert('RGB').crop((0, 84, 1920, 1164))
    im.resize((1000, 562), Image.LANCZOS).save(os.path.join(GUIDES, 'contourner_1.jpg'), quality=86, optimize=True)
    im.resize((640, 360), Image.LANCZOS).save(os.path.join(RACINE, 'enligne/essai_contourner-1-hd.png'), optimize=True)


if __name__ == '__main__':
    if sys.argv[1] == 'jeu':
        jeu()
    else:
        with ThreadPoolExecutor(2) as e:
            for r in e.map(lambda t: photo(t[1], 152 + t[0]), enumerate(sys.argv[2:] or R.LANGUES)):
                print(*r, flush=True)
