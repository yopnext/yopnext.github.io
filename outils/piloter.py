#!/usr/bin/env python3
"""Piloter YopNext pour ordinateur avec de vrais touchers, pour photographier une fenêtre que le robot ne sait pas ouvrir (écran virtuel Xvfb + xdotool).
Une application reste ouverte entre deux commandes ; places en pixels de la photo :
    python3 outils/piloter.py <écran> ouvrir <dossier de données> <largeur> <hauteur> [mots de YopNext…]      (YOPD_BIN = dossier bin compilé)
    python3 outils/piloter.py <écran> [clic x y | glisse x y x2 y2 | ecrit texte | touche nom | attend s | photo fichier] …
    python3 outils/piloter.py <écran> fermer
Le dossier de données contient yop2d/maquette/ : reglages.json (langue, langue_choisie true, taille -1, projet <id>) et projets/<id>/projet.json (+ assets/, vignette.png)."""
import json, os, signal, subprocess, sys, time

E = sys.argv[1]
D = ':' + E
FICHE = '/tmp/piloter_%s.json' % E
env = dict(os.environ, DISPLAY=D)


def x(*a):
    subprocess.run(['xdotool', *map(str, a)], env=env, check=True)


def main(a):
    if a[0] == 'ouvrir':
        dossier, l, h, mots = os.path.abspath(a[1]), a[2], a[3], a[4:]
        ecran = subprocess.Popen(['Xvfb', D, '-screen', '0', '%sx%sx24' % (l, h)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)
        time.sleep(1)
        e = dict(env, HOME=dossier, XDG_DATA_HOME=dossier, LIBGL_ALWAYS_SOFTWARE='1', SDL_AUDIODRIVER='dummy')
        p = subprocess.Popen(['./58_Yop2DMaquette', '-w', '-x', l, '-y', h] + mots, cwd=os.environ['YOPD_BIN'], env=e,
                             stdout=open(os.path.join(dossier, 'journal.txt'), 'w'), stderr=subprocess.STDOUT, start_new_session=True)
        json.dump([p.pid, ecran.pid], open(FICHE, 'w'))
        return
    if a[0] == 'fermer':
        for pid in json.load(open(FICHE)):
            try:
                os.killpg(pid, signal.SIGTERM)
            except OSError:
                pass
        os.remove(FICHE)
        return
    i = 0
    while i < len(a):
        m = a[i]
        if m == 'clic':
            x('mousemove', a[i + 1], a[i + 2]); time.sleep(.15)
            x('mousedown', 1); time.sleep(.12); x('mouseup', 1); time.sleep(.5)
            i += 3
        elif m == 'glisse':
            x1, y1, x2, y2 = map(int, a[i + 1:i + 5])
            x('mousemove', x1, y1); time.sleep(.1); x('mousedown', 1)
            for k in range(1, 13):
                x('mousemove', x1 + (x2 - x1) * k // 12, y1 + (y2 - y1) * k // 12); time.sleep(.05)
            time.sleep(.15); x('mouseup', 1); time.sleep(.4)
            i += 5
        elif m == 'ecrit':
            x('type', '--delay', '60', '--', a[i + 1]); time.sleep(.3); i += 2
        elif m == 'touche':
            x('key', a[i + 1]); time.sleep(.2); i += 2
        elif m == 'attend':
            time.sleep(float(a[i + 1])); i += 2
        elif m == 'photo':
            subprocess.run(['import', '-window', 'root', a[i + 1]], env=env, check=True); i += 2
        else:
            sys.exit('mot inconnu : ' + m)


main(sys.argv[2:])
