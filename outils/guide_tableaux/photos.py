#!/usr/bin/env python3
"""Images de l'aide « Les tableaux de données » (YopNext), prises et essayées par le robot de YopNext (variables YOPD, YOPD_BIN et SORTIE de
outils/guide_bases/recettes.py). Les captures de l'éditeur (tableaux_1..2.jpg) viennent de outils/photos_appli.py.

    python3 photos.py essai             -> joue les 4 recettes, vérifie les valeurs, guides/img/tableaux_3.jpg (la boutique en jeu)
    python3 photos.py noeuds [langue…]  -> guides/img/tableaux/<langue>/<nom>.png"""
import json, os, sys
from concurrent.futures import ThreadPoolExecutor
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '../guide_bases'))
import recettes as R
from recettes import N, obj, robot
from PIL import Image
GUIDES = os.path.join(ICI, '../../guides/img')


def mots(langue):
    if langue == 'fr':
        return dict(monstres='Monstres', boutique='Boutique', vie='vie', attaque='attaque', prix='prix', monstre='monstre', ligne='ligne', epee='Épée', potion='Potion', bouclier='Bouclier', arc='Arc')
    return dict(monstres='Monsters', boutique='Shop', vie='life', attaque='attack', prix='price', monstre='monster', ligne='row', epee='Sword', potion='Potion', bouclier='Shield', arc='Bow')


def tableaux(langue):
    m = mots(langue)
    nom = {'nom': 'Nom' if langue == 'fr' else 'Name', 'sorte': 0}
    return [{'nom': m['monstres'], 'colonnes': [nom, {'nom': m['vie'], 'sorte': 1}, {'nom': m['attaque'], 'sorte': 1}], 'lignes': [['Slime', '10', '2'], ['Orc', '30', '6'], ['Dragon', '120', '18']]},
            {'nom': m['boutique'], 'colonnes': [nom, {'nom': m['prix'], 'sorte': 1}], 'lignes': [[m['epee'], '50'], [m['bouclier'], '35'], [m['potion'], '10'], [m['arc'], '40']]}]


def noeuds(langue='fr'):
    m = mots(langue)
    var = lambda n: {'nom': n, 'sorte': 'entier', 'depart': '0', 'montree': False}
    monstre = obj(m['monstre'], 'forme_rond', 0, 1, teinte='#6BBF4A', variables=[var(m['vie']), var(m['attaque'])])
    bouton, ligne = obj('btn1', 'ui_bouton', 0, -3, texte='btn1', taille=1.5), obj(m['ligne'], 'texte', -20, 0, texte='…')
    return {
        'remplir': ([monstre], [N(1, 'Au démarrage', 2), N(2, 'Remplir depuis le tableau', objet=0, choix=0, texte='Orc')], {}),
        'hasard': ([monstre], [N(1, 'Au démarrage', 2, x=230), N(2, 'Remplir depuis le tableau', objet=0, choix=0, texte='1', lien1=3, x=460), N(3, 'Nombre au hasard', texte='1', texte2='3', x=230, y=150)], {}),
        'lire': ([bouton], [N(1, 'Au clic sur un objet', 2, objet=0, x=230), N(2, 'Modifier variable', variable=m['prix'], texte='0', lien1=3, x=460),
                            N(3, 'Case du tableau', choix=1, texte=m['epee'], texte2=m['prix'], x=230, y=190)], {m['prix']: 0}),
        'boutique': ([ligne], [N(1, 'Au démarrage', 2), N(2, 'Pour chaque ligne', 3, choix=1, x=225), N(3, 'Créer une copie à', 4, objet=0, texte='0', texte2='0', lien2=6, x=460),
                               N(4, 'Modifier le texte', 5, objet=-1, texte='', lien1=8, x=695), N(5, 'Ajouter au texte', objet=-1, texte='', lien1=9, x=930),
                               N(6, 'Calcul', choix=2, texte='0', texte2='-1', lien1=7, x=225, y=210), N(7, 'Numéro en cours', x=20, y=230),
                               N(8, 'Calcul', choix=4, texte='', texte2=' : ', lien1=11, x=460, y=270), N(11, 'Élément en cours', x=225, y=420),
                               N(9, 'Case du tableau', choix=1, texte='1', texte2=m['prix'], lien1=10, x=695, y=270), N(10, 'Élément en cours', x=460, y=460)], {}),
    }


def essai():
    lire = {'remplir': [(2, 'a', '=monstre.vie'), (2, 'b', '=monstre.attaque')], 'hasard': [(2, 'a', '=monstre.vie')], 'lire': [], 'boutique': [(2, 'a', '=count("ligne")')]}
    for i, (nom, (o, n, v)) in enumerate(noeuds().items()):
        if nom == 'boutique':  # un décor derrière la liste, pour la photo du jeu
            o = o + [obj('fond', 'forme_carre', 0, 0, teinte='#2B3A67', echelle=[24.0, 12.0, 1.0], chaine=False, ordre=-9), obj('panneau', 'forme_carre', 0, -1.4, teinte='#1A2340', echelle=[7.0, 7.0, 1.0], chaine=False, ordre=-8),
                     obj('titre', 'texte', 0, 1, texte='Boutique', teinte='#FFC83D', taille=1.5)]
        p = R.projet('fr', o, n, v, lire[nom])
        r = robot.lancer(R.BIN, R.SORTIE, 'tab_' + nom, ['valeurs', 'photos', 'photo1=1.0', R.TAP], lambda b: robot.ecrire(b, p, None), ecran=90 + i)
        print(nom, r[0], [l for l in r[1] if l.startswith('variables :') or '❌' in l])
    im = Image.open(os.path.join(R.SORTIE, 'cas/tab_boutique/jeu1.png')).convert('RGB')
    im.crop((0, 52, 1280, 772)).resize((1000, 562), Image.LANCZOS).save(os.path.join(GUIDES, 'tableaux_3.jpg'), quality=86, optimize=True)


_projet = R.projet
def projet(langue, *a, **k):
    d = json.loads(_projet(langue, *a, **k))
    d['tableaux'] = tableaux(langue)
    return json.dumps(d, ensure_ascii=False)
R.projet = projet
_ecrire = robot.ecrire
def ecrire(b, texte, fichiers=None):  # la grande recette tient dans l'image à 75 %
    if '"Pour chaque ligne"' in texte:
        json.dump({'langue': 'fr', 'langue_choisie': True, 'zoom': 0.75}, open(os.path.join(b, 'reglages.json'), 'w'))
    _ecrire(b, texte, fichiers)
robot.ecrire = ecrire

if __name__ == '__main__':
    if sys.argv[1] == 'essai':
        essai()
    else:
        R.recettes, R.IMAGES = lambda l: {k: v + ([], [], {}) for k, v in noeuds(l).items()}, os.path.join(GUIDES, 'tableaux')
        travail = [(l, n) for l in (sys.argv[2:] or R.LANGUES) for n in noeuds()]
        with ThreadPoolExecutor(4) as e:
            for r in e.map(lambda t: R.photo(t[1][0], t[1][1], 90 + t[0]), enumerate(travail)):
                print(r, flush=True)
