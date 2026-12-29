#!/usr/bin/env python3
"""Contrôle les liens de toutes les pages du site : python3 outils/verifier_liens.py (adresses, ancres, images ; rien n'est modifié)."""
import glob, os, re, sys, urllib.parse
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
pages = [p for p in glob.glob(R + '/**/*.html', recursive=True) if '/outils/' not in p]
textes = {p: open(p, encoding='utf-8').read() for p in pages}
ids = {p: set(re.findall(r'\bid="([^"]+)"', t)) for p, t in textes.items()}
SITE = 'https://yopnext.github.io/'
fautes = set()
for p, t in textes.items():
    for u in set(re.findall(r'(?:href|src)="([^"]+)"', re.sub(r'<script>.*?</script>', '', t, flags=re.S))):
        if u.startswith(SITE):
            base, u = R + '/', './' + u[len(SITE):]
        elif re.match(r'[a-z]+:', u):
            continue
        else:
            base = os.path.dirname(p) + '/'
        chemin, _, ancre = u.partition('#')
        chemin = urllib.parse.unquote(chemin.split('?')[0])
        cible = os.path.normpath(base + chemin) if chemin else p
        if os.path.isdir(cible):
            cible += '/index.html'
        if not os.path.exists(cible) or ancre and cible in ids and urllib.parse.unquote(ancre) not in ids[cible]:
            fautes.add('%s : %s#%s' % (os.path.relpath(p, R), u, ancre))
print(len(pages), 'pages,', len(fautes), 'lien(s) en panne')
print('\n'.join(sorted(fautes)[:40]))
sys.exit(bool(fautes))
