#!/usr/bin/env python3
"""Images des aides « Faire une moto volante (3D) » et « Faire une course (3D) », et de « Collé au bord » (aide interface), prises par le robot de YopNext
(variables YOPD, YOPD_BIN et SORTIE : voir outils/guide_bases/recettes.py).

    python3 photos.py jeu               -> guides/img/vaisseau_1..2.jpg, course_1.jpg, interface_6.jpg (en français) et la vignette du jeu en ligne
    python3 photos.py noeuds [langue…]  -> guides/img/vaisseau/<langue>/*.png et guides/img/course/<langue>/*.png"""
import json, os, sys
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '../guide_bases'))
import recettes as R
from recettes import N, robot
sys.path.insert(0, os.path.join(os.environ['YOPD'], 'outils_essai/motos'))
RACINE = os.path.join(ICI, '../..')
GUIDES = os.path.join(RACINE, 'guides/img')
M = {  # (moto, rivale, fini, texte d'arrivée, loin, place)
    'fr': ('Moto', 'Rivale', 'finis', 'Arrivée !', 'loin', 'place'), 'en': ('Bike', 'Rival', 'done', 'Finish!', 'far', 'position'), 'es': ('Moto', 'Rival', 'hechas', '¡Meta!', 'lejos', 'puesto'),
    'de': ('Bike', 'Gegner', 'fertig', 'Ziel!', 'weit', 'platz'), 'it': ('Moto', 'Rivale', 'finiti', 'Arrivo!', 'lontano', 'posto'), 'pt': ('Moto', 'Rival', 'feitas', 'Chegada!', 'longe', 'posicao'),
    'ru': ('Мотоцикл', 'Соперник', 'готово', 'Финиш!', 'далеко', 'место'), 'id': ('Motor', 'Lawan', 'selesai', 'Finis!', 'jauh', 'posisi'), 'tr': ('Motor', 'Rakip', 'biten', 'Bitiş!', 'uzak', 'yer'),
    'zh': ('摩托', '对手', '完成', '到达终点！', '远', '名次'), 'ja': ('バイク', 'ライバル', '終えた', 'ゴール！', '遠さ', '順位'), 'ar': ('دراجة', 'منافس', 'منتهية', 'الوصول!', 'بعيد', 'مركز'), 'fa': ('موتور', 'رقیب', 'تمام', 'پایان!', 'دور', 'جایگاه')}


def noeuds(l='fr'):
    _, _, finis, bravo, loin, place = M[l]
    if l != 'fr':  # les textes des aides disent `track` et `{position}` dans ces langues
        finis, loin, place = 'done', 'far', 'position'
    dep, course = N(1, 'Au démarrage', 2), lambda i, choix, x: N(i, 'Course (3D)', objet=0, choix=choix, x=x, y=185)
    var = lambda i, suite, v, vert, **a: N(i, 'Modifier variable', suite, variable=v, texte='0', lien1=vert, **a)
    return {
        'vaisseau/turbo': ([], [N(1, 'Quand touche un tag', 2, objet=0, texte='turbo'), N(2, 'Turbo (véhicule 3D)', objet=0, texte='45', texte2='1.3')]),
        'vaisseau/depart': ([], [dep, N(2, 'Commander le véhicule (3D)', 3, objet=0, choix=0), N(3, 'Attendre', 4, valeur=3.0), N(4, 'Commander le véhicule (3D)', objet=0, choix=1)]),
        'course/rivale': ([], [dep, N(2, 'Suivre le parcours', objet=1, choix=4, texte='piste' if l == 'fr' else 'track', texte2='22')]),
        'course/place': ([place], [N(1, 'Toutes les', 2, valeur=0.2), var(2, -1, place, 3), course(3, 0, 20)]),
        'course/arrivee': ([finis], [N(1, 'Quand un tour est fini', 2, objet=0), var(2, 3, finis, 9), N(3, 'Si variable', 4, variable=finis, choix=4, texte='3'), N(4, 'Afficher', 5, texte=bravo),
                                     N(5, 'Commander le véhicule (3D)', objet=0, choix=0), course(9, 2, 20)]),
        'course/piste': ([loin], [N(1, 'Toutes les', 2, valeur=1.0), var(2, 3, loin, 9), N(3, 'Si variable', 4, variable=loin, choix=2, texte='20'), N(4, 'Commander le véhicule (3D)', objet=0, choix=8), course(9, 4, 20)]),
    }


def photo(l, nom, ecran):
    variables, liste = noeuds(l)[nom]
    moto, fichiers = json.loads(robot.vaisseau()[0]), robot.vaisseau()[1]
    s = moto['scenes'][0]
    s['objets'] = [dict(s['objets'][0], nom=M[l][0]), dict(s['objets'][1], nom=M[l][1])] + s['objets'][3:]
    liste = [dict(n, x=n['x'] + 260, y=n['y'] + 50) for n in liste]
    s['noeuds'] = liste
    s['reglages'].pop('suivi', None)
    moto['variables'] = [{'nom': v, 'sorte': 'entier', 'depart': '0', 'montree': False} for v in variables]
    cas = 'pv_%s_%s' % (l, nom.replace('/', '_'))
    r = robot.lancer(R.BIN, R.SORTIE, cas, ['photo_noeuds', 'photos', 'fenetre=2200x900', 'gestes=0', 'langue=' + l], lambda b: robot.ecrire(b, json.dumps(moto, ensure_ascii=False), fichiers), ecran=ecran)
    im = Image.open(os.path.join(R.SORTIE, 'cas', cas, 'noeuds.png')).convert('RGB').crop((0, 64, 2200, 900))
    fond, px = im.getpixel((2180, 820)), im.load()
    plein = [(x, y) for x in range(200, 2200, 2) for y in range(0, 836, 2) if sum(abs(a - b) for a, b in zip(px[x, y], fond)) > 40]
    xs, ys = [x for x, _ in plein], [y for _, y in plein]
    f = os.path.join(GUIDES, nom.split('/')[0], l, nom.split('/')[1] + '.png')
    os.makedirs(os.path.dirname(f), exist_ok=True)
    im.crop((min(xs) - 30, max(0, min(ys) - 30), min(2200, max(xs) + 30), max(ys) + 30)).quantize(128, dither=0).save(f, optimize=True)
    return l, nom, r[0], [x for x in r[1] if x.startswith('❌')]


def jeu():
    import creer_motos as c
    p, fichiers = c.projet(True)   # la moto du joueur conduite par le robot
    texte = json.dumps(p, ensure_ascii=False)
    q = json.loads(texte)          # le HUD ouvert dans l'éditeur, un bouton choisi
    hud = q['scenes'][1]
    hud['objets'] = [o for o in hud['objets'] if o['nom'] == 'Accélérer']
    q.update(scenes=[hud], depart=0, courante=0)
    vue = ';'.join('0' * 70)
    cas = {'motos_a': (texte, ['photos', 'photo1=8.0', 'gestes=' + vue, 'fenetre=1920x1200']), 'motos_b': (texte, ['photos', 'photo1=27', 'gestes=' + vue, 'fenetre=1920x1200']),
           'motos_c': (texte, ['photos', 'photo1=17', 'gestes=' + vue, 'fenetre=2000x923']), 'motos_hud': (json.dumps(q, ensure_ascii=False), ['photo_texte', 'gestes=0'])}
    with ThreadPoolExecutor(2) as e:
        for r in e.map(lambda t: (t[1],) + tuple(robot.lancer(R.BIN, R.SORTIE, t[1], cas[t[1]][1], lambda b: robot.ecrire(b, cas[t[1]][0], fichiers), ecran=90 + t[0])[:1]), enumerate(cas)):
            print(*r, flush=True)
    def jpg(cas, source, sortie, cadre, large=1000):
        im = Image.open(os.path.join(R.SORTIE, 'cas', cas, source)).convert('RGB').crop(cadre)
        im.resize((large, round(im.height * large / im.width)), Image.LANCZOS).save(os.path.join(GUIDES, sortie), quality=86, optimize=True)
    print(robot.lancer(R.BIN, R.SORTIE, 'vs_fenetre', ['photos', 'gestes=0'], lambda b: robot.ecrire(b, *robot.vaisseau()), ecran=99)[0])
    jpg('motos_a', 'jeu1.png', 'vaisseau_1.jpg', (0, 84, 1920, 1164))
    jpg('vs_fenetre', 'fenetre.png', 'vaisseau_2.jpg', (0, 0, 1280, 800))
    jpg('motos_b', 'jeu1.png', 'course_1.jpg', (0, 84, 1920, 1164))
    jpg('motos_c', 'jeu1.png', 'interface_6.jpg', (0, 57, 2000, 923))
    Image.open(os.path.join(R.SORTIE, 'cas/motos_a/jeu1.png')).convert('RGB').crop((0, 84, 1920, 1164)).resize((640, 360), Image.LANCZOS).save(os.path.join(RACINE, 'enligne/motos_desert-1-hd.png'), optimize=True)


if __name__ == '__main__':
    if sys.argv[1] == 'jeu':
        jeu()
    else:
        noms = os.environ['RECETTE'].split(',') if os.environ.get('RECETTE') else list(noeuds())
        with ThreadPoolExecutor(4) as e:
            for r in e.map(lambda t: photo(t[1][0], t[1][1], 100 + t[0]), enumerate((l, n) for l in (sys.argv[2:] or R.LANGUES) for n in noms)):
                print(*r, flush=True)
