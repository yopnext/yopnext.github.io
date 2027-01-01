#!/usr/bin/env python3
"""Photos de la page « Créer un jeu Android sans programmer » : l'application pour ordinateur, de vrais touchers, dans chaque langue. Le jeu (projet.json) a été fabriqué à la main en suivant la page.
    YOPD_BIN=<dossier bin compilé> [YOPD=<clone du moteur>] python3 outils/page_premier_jeu/photos.py [langues] [numéros]     -> guides/img/premier_jeu/<langue>/0..8.jpg (application 316 ou plus)"""
import json, os, shutil, subprocess, sys, tempfile, time
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
ICI = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(ICI, '..', '..', 'guides', 'img')
BASE = tempfile.mkdtemp()
# langue -> (bouton « Nœuds », icône « Tout voir » de la page des nœuds : leur place change avec la longueur des mots, le texte du score)
LANGUES = {'fr': (340, 684, 'Score : '), 'en': (345, 687, 'Score: '), 'es': (430, 773, 'Puntos: '), 'de': (390, 734, 'Punkte: '), 'it': (385, 724, 'Punti: '), 'pt': (390, 731, 'Pontos: '),
           'ru': (365, 704, 'Очки: '), 'id': (345, 685, 'Skor: '), 'tr': (354, 708, 'Skor: '), 'zh': (311, 651, '分数：'), 'ja': (391, 733, 'スコア：'), 'ar': (329, 669, 'النقاط: '), 'fa': (316, 656, 'امتیاز: ')}
LIGNE = {'Rectangle': 115, 'Lutin': 149, 'Pièce': 183, 'Pièce 3': 252}   # hauteur du nom dans la liste des objets
JOUER, MONTER, DESCENDRE = ('clic', 1212, 21), ('glisse', 1200, 345, 1200, 760), ('glisse', 1160, 700, 1160, 150)
# numéro -> (objets gardés ou None = tous, garder les nœuds ?, gestes, partie de la photo)
PHOTOS = {
    1: ('accueil', False, ('clic', 968, 32, 'attend', 1), (0, 0, 1280, 420)),
    2: (['Rectangle'], False, ('clic', 90, LIGNE['Rectangle'], 'attend', 1), None),
    3: (['Rectangle', 'Lutin'], False, ('clic', 90, LIGNE['Lutin'], 'attend', .5, *DESCENDRE, 'clic', 1000, 68, 'attend', .5, 'clic', 1090, 558, 'attend', .8), None),
    4: (['Rectangle', 'Lutin', 'Pièce', 'Pièce 2', 'Pièce 3'], False, ('clic', 90, LIGNE['Pièce 3'], 'attend', 1), None),
    6: (None, True, ('clic', 'NOEUDS', 21, 'attend', 1, 'clic', 'TOUT', 21, 'attend', 1), (560, 325, 1275, 500)),
    7: (None, True, ('clic', 54, 21, 'attend', .8, 'clic', 180, 183, 'attend', 1), None),
    0: (None, True, None, (0, 62, 1280, 780)),
}


def traduire(d, langue):
    """Le jeu dans la langue de la photo : noms donnés par YopNext aux objets, textes, et le tag « coin » hors du français (comme dans les aides)."""
    if langue == 'fr':
        return
    mots = json.load(open(os.path.join(os.environ.get('YOPD', '/home/user/YopD'), 'bin/Data/Yop/langues/%s.json' % langue), encoding='utf-8'))
    d['nom'] = mots['Mon jeu']
    s = d['scenes'][0]
    s['nom'] = mots['Scène'] + ' 1'
    for o in s['objets']:
        nom, _, numero = o['nom'].partition(' ')
        o['nom'] = mots[nom] + (' ' + numero if numero else '')
        if 'tag' in o:
            o['tag'] = 'coin'
        if 'texte' in o:
            o['texte'] = LANGUES[langue][2] + '{score}'
    for c in s['noeuds']:
        c['texte'] = {'piece': 'coin', 'Gagné !': mots['Gagné !']}.get(c.get('texte'), c.get('texte', ''))


def faire(quoi):
    langue, n = quoi
    garde, noeuds, gestes, zone = PHOTOS[n]
    d = json.load(open(os.path.join(ICI, 'projet.json'), encoding='utf-8'))
    s = d['scenes'][0]
    if garde and garde != 'accueil':
        s['objets'] = [o for o in s['objets'] if o['nom'] in garde]
    if not noeuds:
        s['noeuds'] = []
    traduire(d, langue)
    places = {'NOEUDS': LANGUES[langue][0], 'TOUT': LANGUES[langue][1]}
    img = os.path.join(IMG, 'premier_jeu', langue)
    os.makedirs(img, exist_ok=True)
    dossier = os.path.join(BASE, langue + str(n)); m = os.path.join(dossier, 'yop2d/maquette'); ou = os.path.join(m, 'projets/jeu')
    os.makedirs(m)
    reglages = {'langue': langue, 'langue_choisie': True, 'taille': -1, 'petite_pc': True}
    if garde != 'accueil':
        os.makedirs(ou); json.dump(d, open(ou + '/projet.json', 'w'), ensure_ascii=False); reglages['projet'] = 'jeu'
    json.dump(reglages, open(m + '/reglages.json', 'w'))
    ecran = str(200 + 10 * list(LANGUES).index(langue) + n)
    P = lambda *a: subprocess.run([sys.executable, os.path.join(ICI, '..', 'piloter.py'), ecran, *map(str, a)], check=True)
    f = dossier + '/p.png'
    P('ouvrir', dossier, 1280, 800, *([] if garde == 'accueil' else ['direct']))
    try:
        P('attend', 9)
        if gestes:
            P(*[places.get(g, g) for g in gestes], 'photo', f)
        else:   # une partie : à droite, et un saut vers la 2e pièce
            P(*JOUER, 'attend', 1.5)
            x = lambda *a: subprocess.run(['xdotool', *a], env=dict(os.environ, DISPLAY=':' + ecran), check=True)
            x('keydown', 'Right'); time.sleep(1.1); x('keydown', 'space'); time.sleep(.2)
            P('photo', f); x('keyup', 'space'); time.sleep(1.3); P('photo', dossier + '/fin.png'); x('keyup', 'Right')
            Image.open(dossier + '/fin.png').convert('RGB').crop(zone).save(os.path.join(img, '8.jpg'), quality=86)
    finally:
        P('fermer')
    im = Image.open(f).convert('RGB')
    if n == 6:   # la même suite de nœuds en deux photos, pour lire les mots : les 3 premiers, puis les 2 derniers
        im.crop((20, 340, 760, 500)).save(os.path.join(img, '5.jpg'), quality=88, optimize=True)
    (im.crop(zone) if zone else im).save(os.path.join(img, '%d.jpg' % n), quality=86, optimize=True)


numeros = [int(a) for a in sys.argv[1:] if a.isdigit()] or list(PHOTOS)
langues = [a for a in sys.argv[1:] if not a.isdigit()] or list(LANGUES)
with ThreadPoolExecutor(3) as e:
    list(e.map(faire, [(l, n) for l in langues for n in numeros]))
shutil.rmtree(BASE)
