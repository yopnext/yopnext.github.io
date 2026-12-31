#!/usr/bin/env python3
"""Captures de l'éditeur pour les aides « Terrain 3D », « Tableaux de données » et « La vidéo » : YopNext est ouvert dans un écran virtuel, de vrais
touchers (xdotool), des captures (import, d'ImageMagick). En français.

    YOPD=<clone de YopNext> YOPD_BIN=<dossier bin> SORTIE=<dossier de travail> python3 photos_appli.py [terrain] [tableaux] [video]"""
import base64, json, os, shutil, struct, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.join(os.environ['YOPD'], 'outils_essai/controle'))
import robot
from PIL import Image
BIN, SORTIE = os.environ['YOPD_BIN'], os.path.join(os.environ['SORTIE'], 'appli')
GUIDES = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../guides/img')


class Appli:
    def __init__(self, nom, projet, mots=(), ecran=200, fichiers=None, attente=5):
        self.dossier = os.path.join(SORTIE, nom)
        shutil.rmtree(self.dossier, ignore_errors=True)
        self.base = os.path.join(self.dossier, 'donnees/yop2d/maquette')
        os.makedirs(self.base)
        robot.ecrire(self.base, projet, fichiers)
        json.dump({'langue': 'fr', 'langue_choisie': True, 'projet': 'controle'}, open(self.base + '/reglages.json', 'w'))
        self.env = dict(os.environ, HOME=self.dossier, XDG_DATA_HOME=self.dossier + '/donnees', LIBGL_ALWAYS_SOFTWARE='1', SDL_AUDIODRIVER='dummy', DISPLAY=':%d' % ecran)
        self.x = subprocess.Popen(['Xvfb', ':%d' % ecran, '-screen', '0', '1280x800x24'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        time.sleep(1)
        self.p = subprocess.Popen(['./' + robot.PROGRAMME, '-w', '-x', '1280', '-y', '800', 'direct', 'langue=fr'] + list(mots), cwd=BIN, env=self.env,
                                  stdout=open(self.dossier + '/journal.txt', 'w'), stderr=subprocess.STDOUT)
        time.sleep(attente)

    def _do(self, *a):
        subprocess.run(['xdotool'] + [str(v) for v in a], env=self.env)

    def toucher(self, x, y, apres=0.8):
        self.tirer([(x, y)], apres=apres)

    def tirer(self, points, pas=12, apres=0.5):
        self._do('mousemove', *points[0])
        time.sleep(0.15)
        self._do('mousedown', 1)
        time.sleep(0.2)
        for (x, y), (x2, y2) in zip(points, points[1:]):
            for i in range(1, pas + 1):
                self._do('mousemove', int(x + (x2 - x) * i / pas), int(y + (y2 - y) * i / pas))
                time.sleep(0.05)
        self._do('mouseup', 1)
        time.sleep(apres)

    def photo(self, nom, zone=(0, 0, 1280, 800)):
        f = self.dossier + '/' + nom + '.png'
        subprocess.run(['import', '-window', 'root', f], env=self.env)
        im = Image.open(f).convert('RGB').crop(zone)
        im.resize((1000, round(1000 * im.height / im.width)), Image.LANCZOS).save(os.path.join(GUIDES, nom + '.jpg'), quality=85, optimize=True)

    def projet(self):
        return json.load(open(os.path.join(self.base, 'projets/controle/projet.json')))

    def fin(self):
        self.p.terminate(); time.sleep(0.5); self.p.kill(); self.x.terminate(); self.x.wait()


def projet(mode, objets, noeuds=(), tableaux=(), **a):
    return json.dumps({'version': 2, 'nom': 'Aide', 'mode': mode, 'ecran': 'paysage', 'variables': [], 'tableaux': list(tableaux), 'courante': 0, 'depart': 0, 'fonctions': [],
                       'scenes': [dict({'nom': 'Vallée' if mode == '3d' else 'Jeu', 'mode': mode, 'objets': objets, 'variables': [], 'noeuds': list(noeuds)}, **a)]}, ensure_ascii=False)


VUE = {'x': 0.0, 'z': 0.0, 'tour': 0.0, 'hauteur': 28.0, 'distance': 20.0}
CIEL = {'ciel_photo': 'jour'}


def terrain(i):
    nom, mots = [('terrain_1', ['onglet0']), ('terrain_2', ['collines', 'onglet1']), ('terrain_3', ['vallee', 'arbres', 'onglet2']),
                 ('terrain_4', ['iles', 'onglet3']), ('terrain_5', ['vallee', 'arbres', 'mapsauver', 'onglet4'])][i]
    a = Appli(nom, projet('3d', [], vue=VUE, reglages=CIEL), ['terrain'] + mots, 200 + i, attente=8)
    if nom == 'terrain_1':  # la liste des modèles, « Montagnes », puis « Créer »
        a.toucher(180, 508, 1.2)
        a.toucher(75, 578, 1.2)
        a.toucher(410, 508, 4)
        a.toucher(260, 755, 1)  # « Vue » : un doigt tourne autour, on se baisse un peu
        a.tirer([(900, 400), (900, 330)])
        a.toucher(260, 755, 1)
    if nom == 'terrain_2':  # un chemin de terre peint au doigt
        a.toucher(160, 238)
        for _ in range(3):
            a.tirer([(600, 780), (760, 640), (700, 520), (880, 430), (840, 340)], pas=14)
    a.photo(nom)
    if nom == 'terrain_3':
        for _ in range(30):  # l'enregistrement automatique
            time.sleep(1)
            if 'terrain' in a.projet()['scenes'][0]:
                break
        json.dump(a.projet(), open(os.path.join(SORTIE, 'vallee.json'), 'w'))
    a.fin()
    return nom


def terrain_jeu():
    """Le même terrain en jeu : le camion est posé dans l'herbe, au bord de l'eau, la caméra derrière lui."""
    d = json.load(open(os.path.join(SORTIE, 'vallee.json')))
    t = d['scenes'][0]['terrain']
    h = struct.unpack('<%dH' % (161 * 161), base64.b64decode(t['hauteurs']))
    haut = lambda x, z: h[round(z / t['pas'] + 80) * 161 + round(x / t['pas'] + 80)] / 1024 - 16
    print('relief', haut(0, 0), haut(8, 0), haut(-8, 0), haut(12, 0), haut(-12, 0))
    x = next(x for x in range(0, 40) if haut(x, 0) > t['eau']['hauteur'] + 0.6)
    camion = dict(nom='camion', modele='vehicle-truck-yellow', x=float(x + 2), y=0.0, z=0.0, angle=0.0, taille=1.0, comportement=3, reglages={'commandes': 1})
    d['scenes'][0]['objets'] = [camion]
    d['scenes'][0]['noeuds'] = [robot.noeud(1, 'Au démarrage', 2), robot.noeud(2, 'Vue de la caméra (3D)', objet=0, choix=0)]
    a = Appli('terrain_6', json.dumps(d), [], 206, attente=7)
    a.toucher(1200, 32, 5)
    a.photo('terrain_6', (0, 52, 1280, 772))
    a.fin()


def tableaux():
    ob = dict(nom='monstre', modele='forme_rond', x=0, y=0, z=0, angle=0, taille=1, comportement=0)
    a = Appli('tableaux', projet('2d', [ob], cadre={'x': 0.0, 'y': 0.0, 'hauteur': 9.0}), [], 207)
    a.toucher(195, 32)
    a.toucher(308, 273, 1.5)
    a.toucher(640, 212, 1.5)
    a.photo('tableaux_1', (0, 0, 1280, 420))
    a.toucher(300, 92, 1.5)
    a.photo('tableaux_2', (0, 0, 1280, 480))
    a.fin()


def video():
    """La vidéo de la capture : une promenade au-dessus de la vallée (image du terrain, ffmpeg)."""
    f = os.path.join(SORTIE, 'vallee.mp4')
    im = Image.open(os.path.join(SORTIE, 'terrain_3/terrain_3.png')).convert('RGB').crop((480, 60, 1280, 510))
    im.save(os.path.join(SORTIE, 'v.png'))
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-loop', '1', '-i', os.path.join(SORTIE, 'v.png'), '-t', '20', '-r', '25', '-vf', 'scale=640:360', '-pix_fmt', 'yuv420p', f], check=True)
    for nom, taille, ecran in (('video_1', 1.0, 208), ('video_2', 2.5, 209)):  # les réglages, puis la vidéo en plein écran dans le jeu
        ob = dict(nom='intro', modele='video', x=0, y=0, z=0, angle=0, taille=taille, comportement=0, video='perso:Videos/vallee.mp4')
        a = Appli(nom, projet('2d', [ob], cadre={'x': 0.0, 'y': 0.0, 'hauteur': 9.0}), [], ecran, {'Videos/vallee.mp4': open(f, 'rb').read()})
        if taille == 1.0:
            a.toucher(640, 520)
            a.toucher(990, 332)
            a.tirer([(1080, 500), (1080, 330)], apres=1.5)
            a.photo(nom)
        else:
            a.toucher(1200, 32, 3)
            a.photo(nom, (0, 52, 1280, 772))
        a.fin()


if __name__ == '__main__':
    os.makedirs(SORTIE, exist_ok=True)
    quoi = sys.argv[1:] or ['terrain', 'tableaux', 'video']
    if 'terrain' in quoi:
        with ThreadPoolExecutor(3) as e:
            print(list(e.map(terrain, [int(i) for i in os.environ.get('TERRAIN', '01234')])))
    with ThreadPoolExecutor(3) as e:
        for t in [e.submit(f) for n, f in (('terrain', terrain_jeu), ('tableaux', tableaux), ('video', video)) if n in quoi]:
            t.result()
