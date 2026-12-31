#!/usr/bin/env python3
"""Essai et images de l'aide « Le pantin physique » (YopNext), avec le robot de YopNext (variables YOPD, YOPD_BIN et SORTIE : voir outils/guide_bases/recettes.py).

    python3 photos.py essai               -> le nœud « Moteur du pantin » fait rouler puis arrête le buggy
    python3 photos.py outil               -> guides/img/pantin_1..3.jpg (l'outil Pantin, en français)
    python3 photos.py noeuds [langue…]    -> guides/img/pantin/<langue>/rouler.png
    python3 photos.py liaisons [langue…]  -> guides/img/pantin/<langue>/liaisons.jpg (l'exemple « Toutes les liaisons »)"""
import json, os, sys, zipfile
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '../guide_bases'))
import recettes as R
from recettes import N, robot
GUIDES = os.path.join(ICI, '../../guides/img')
ZIP = os.path.join(ICI, '../../enligne/liaisons-1.zip')


def jpg(im, nom, large=1000):
    f = os.path.join(GUIDES, nom)
    os.makedirs(os.path.dirname(f), exist_ok=True)
    im.resize((large, round(im.height * large / im.width)), Image.LANCZOS).save(f, quality=85, optimize=True)


def essai():
    texte, fichiers = robot.buggy_pantin()
    p = json.loads(texte)
    s = p['scenes'][0]
    k = next(i for i, o in enumerate(s['objets']) if o['modele'] == 'pantin')
    nom = s['objets'][k]['nom']
    lire = lambda i, v, suite: N(i, 'Modifier variable', suite, variable=v, texte='=%s.x' % nom)
    s['noeuds'] = [N(1, 'Au démarrage', 2), N(2, 'Moteur du pantin', 3, objet=k, texte2='0'), N(3, 'Attendre', 4, valeur=2.0), lire(4, 'depart', 5), N(5, 'Moteur du pantin', 6, objet=k, texte2='1.5'),
                   N(6, 'Attendre', 7, valeur=3.0), lire(7, 'roule', 8), N(8, 'Moteur du pantin', objet=k, texte2='-1.5'), N(11, 'Au démarrage', 12), N(12, 'Attendre', 13, valeur=9.0), lire(13, 'recule', -1)]
    p['variables'] = [{'nom': v, 'sorte': 'virgule', 'depart': '-99', 'montree': False} for v in ('depart', 'roule', 'recule')]
    r = robot.lancer(R.BIN, R.SORTIE, 'pantin_essai', ['valeurs', 'photos', 'photo1=4', 'gestes=' + ';'.join('0' * 24)], lambda b: robot.ecrire(b, json.dumps(p), fichiers), ecran=190)
    print(r[0], [l for l in r[1] if l.startswith(('variables', '❌')) or 'racine' in l])


def outil():
    texte, fichiers = robot.buggy_pantin()
    print(robot.lancer(R.BIN, R.SORTIE, 'pantin_outil', ['pantinphysique'], lambda b: robot.ecrire(b, texte, fichiers), ecran=191)[0])
    for source, n in ((1, 1), (3, 2), (5, 3)):
        jpg(Image.open(os.path.join(R.SORTIE, 'cas/pantin_outil/physique_%d.png' % source)).convert('RGB').crop((0, 60, 1280, 800)), 'pantin_%d.jpg' % n)


def liaisons(langue, ecran):
    z = zipfile.ZipFile(ZIP)
    cas = 'pantin_liaisons_' + langue
    texte = z.read('projet.json').decode()
    if langue != 'fr':  # les noms des cases, dans la langue
        noms = json.loads(z.read('textes.json'))[langue]['textes']
        p = json.loads(texte)
        for o in p['scenes'][0]['objets']:
            if o.get('texte') in noms:
                o['texte'] = noms[o['texte']]
        texte = json.dumps(p, ensure_ascii=False)
    fichiers = {n[7:]: z.read(n) for n in z.namelist() if n.startswith('assets/')}
    r = robot.lancer(R.BIN, R.SORTIE, cas, ['photos', 'photo1=1.2', 'fenetre=1920x1200', 'gestes=0;0;0', 'langue=' + langue], lambda b: robot.ecrire(b, texte, fichiers), ecran=ecran)
    jpg(Image.open(os.path.join(R.SORTIE, 'cas', cas, 'jeu1.png')).convert('RGB').crop((110, 120, 1810, 1160)), 'pantin/%s/liaisons.jpg' % langue, 900)
    return langue, r[0]


def noeuds(langue):
    buggy = R.obj('Buggy', 'forme_carre', 0, 0)
    return [buggy], [N(1, 'Bouton appuyé', 2, choix=1, x=20), N(2, 'Moteur du pantin', objet=0, texte2='2', x=250), N(3, 'Bouton relâché', 4, choix=1, x=20, y=210), N(4, 'Moteur du pantin', objet=0, texte2='0', x=250, y=210)]


if __name__ == '__main__':
    langues = sys.argv[2:] or R.LANGUES
    if sys.argv[1] in ('essai', 'outil'):
        globals()[sys.argv[1]]()
    elif sys.argv[1] == 'liaisons':
        with ThreadPoolExecutor(3) as e:
            for r in e.map(lambda t: liaisons(t[1], 192 + t[0]), enumerate(langues)):
                print(*r, flush=True)
    else:
        R.IMAGES = os.path.join(GUIDES, 'pantin')
        R.recettes = lambda l: {'rouler': (*noeuds(l), {}, [], [], {})}
        with ThreadPoolExecutor(3) as e:
            for r in e.map(lambda t: R.photo(t[1], 'rouler', 210 + t[0]), enumerate(langues)):
                print(r, flush=True)
