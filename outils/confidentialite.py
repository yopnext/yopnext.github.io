"""La page « Confidentialité » de YopNext (confidentialite.html, français puis anglais), écrite par generer_site.py.
NOUVEAU SIGNAL de statistiques dans YopNext = le dire ici, dans les deux langues, et changer DATE."""
DATE = ('29 décembre 2026', 'December 29, 2026')
LIEN = {'fr': 'Confidentialité', 'en': 'Privacy', 'es': 'Privacidad', 'de': 'Datenschutz', 'it': 'Privacy', 'pt': 'Privacidade', 'ru': 'Конфиденциальность',
        'id': 'Privasi', 'tr': 'Gizlilik', 'zh': '隐私', 'ja': 'プライバシー', 'ar': 'الخصوصية', 'fa': 'حریم خصوصی'}

FR = """<p>YopNext ne collecte <strong>aucune donnée personnelle</strong>. Il envoie seulement quelques statistiques d'utilisation <strong>anonymes</strong>, que vous pouvez désactiver à tout moment. Vos projets restent sur votre appareil.</p>
<p>Si la case « Statistiques » de l'écran d'accueil de YopNext est cochée (elle l'est par défaut), YopNext envoie de courts signaux :</p>
<ul>
<li>à l'ouverture et à la sortie de l'application, avec la durée d'utilisation, la mémoire de l'appareil (en Go) et la langue choisie dans YopNext ;</li>
<li>à la création d'un projet, avec seulement son genre (2D ou 3D) ;</li>
<li>au lancement d'un test de jeu, avec seulement son genre (2D ou 3D) ;</li>
<li>quand vous ouvrez un exemple, ou téléchargez un projet en ligne ou un module : le nom de cet exemple, de ce projet ou de ce module (ce sont les nôtres, jamais les vôtres) ;</li>
<li>la première fois que vous ouvrez un outil (Musique, Animation, Scripts…) : seulement le nom de l'outil ;</li>
<li>quand un jeu est exporté (APK ou jeu web) ;</li>
<li>si YopNext s'est fermé tout seul : pendant un jeu ou dans l'éditeur, en 2D ou en 3D.</li>
</ul>
<p>Chaque signal contient aussi la version de YopNext, la version d'Android, la langue de l'appareil et son modèle (par exemple « Galaxy A25 » : le modèle, pas un numéro propre à votre appareil), ainsi qu'un numéro tiré au hasard à chaque ouverture, qui ne permet pas de vous reconnaître d'une fois sur l'autre.</p>
<p>YopNext n'envoie jamais de nom, d'adresse e-mail ni d'identifiant de l'appareil, et rien du contenu de vos projets (noms, images, sons, textes, scripts). Les jeux exportés avec YopNext n'envoient aucune statistique. YopNext se connecte aussi au site de YopNext (GitHub Pages) pour la liste des projets en ligne, les modules et les aides : aucune donnée vous concernant n'est envoyée lors de ces connexions.</p>
<p>Pour désactiver : décochez « Statistiques » sur l'écran d'accueil de YopNext. Plus aucun signal n'est envoyé.</p>
<h2>Service utilisé</h2>
<p>Les statistiques sont reçues par <a href="https://posthog.com">PostHog</a>, un service de statistiques hébergé en Europe (Francfort). Les événements sont anonymes : aucun profil de personne n'est créé, et l'identifiant d'une ouverture de l'appli est tiré au hasard et n'est jamais enregistré. Le pays est estimé à partir de la connexion, sans conserver d'adresse IP.</p>
<h2>Publicité, partage, enfants</h2>
<p>YopNext ne contient aucune publicité, ne vend ni ne partage de données avec des tiers, et ne collecte aucune donnée personnelle, y compris auprès des enfants.</p>
<h2>Contact</h2>
<p>Pour toute question : <a href="mailto:yop2ddev@gmail.com">yop2ddev@gmail.com</a>, ou sur <a href="https://discord.gg/nHqCcqHZNQ">Discord</a> et <a href="https://t.me/+7PQ9WKw7n645Y2Zk">Telegram</a>.</p>"""

EN = """<p>YopNext collects <strong>no personal data</strong>. It only sends a few <strong>anonymous</strong> usage statistics, which you can turn off at any time. Your projects stay on your device.</p>
<p>When the "Statistics" box on YopNext's home screen is checked (it is by default), YopNext sends short signals:</p>
<ul>
<li>when the app opens and when you leave it, with the usage duration, the device memory (in GB) and the language chosen in YopNext;</li>
<li>when a project is created, with only its kind (2D or 3D);</li>
<li>when a game test is started, with only its kind (2D or 3D);</li>
<li>when you open an example, or download an online project or a module: the name of that example, project or module (they are ours, never yours);</li>
<li>the first time you open a tool (Music, Animation, Scripts…): only the name of the tool;</li>
<li>when a game is exported (APK or web game);</li>
<li>if YopNext closed by itself: during a game or in the editor, in 2D or in 3D.</li>
</ul>
<p>Each signal also contains the YopNext version, the Android version, the device language and its model (for example "Galaxy A25": the model, not a number unique to your device), plus a number drawn at random at each launch, which cannot recognize you from one time to the next.</p>
<p>YopNext never sends a name, an email address or a device identifier, and nothing from your projects (names, images, sounds, texts, scripts). Games exported with YopNext send no statistics at all. YopNext also connects to the YopNext website (GitHub Pages) for the list of online projects, the modules and the help pages: no data about you is sent during these connections.</p>
<p>To turn it off: uncheck "Statistics" on YopNext's home screen. No more signals are sent.</p>
<h2>Service used</h2>
<p>Statistics are received by <a href="https://posthog.com">PostHog</a>, an analytics service hosted in Europe (Frankfurt). Events are anonymous: no person profile is created, and the identifier of an app opening is picked at random and never saved. The country is estimated from the connection, without storing the IP address.</p>
<h2>Advertising, sharing, children</h2>
<p>YopNext contains no advertising, does not sell or share any data with third parties, and collects no personal data, including from children.</p>
<h2>Contact</h2>
<p>Questions: <a href="mailto:yop2ddev@gmail.com">yop2ddev@gmail.com</a>, or on <a href="https://discord.gg/nHqCcqHZNQ">Discord</a> and <a href="https://t.me/+7PQ9WKw7n645Y2Zk">Telegram</a>.</p>"""


def faire():
    from generer_site import SITE
    return """<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Confidentialité | YopNext</title>
<meta name="description" content="YopNext : statistiques anonymes uniquement, désactivables, aucune donnée personnelle.">
<link rel="canonical" href="%sconfidentialite.html">
<link rel="icon" href="img/icone.png">
<link rel="stylesheet" href="guides/guide.css">
</head>
<body>
<header><a href="fr/">← YopNext</a> · <a href="#en">English</a><h1>Politique de confidentialité</h1><p>Dernière mise à jour : %s</p></header>
<main>
<section id="fr">
%s
</section>
<section id="en" lang="en">
<h1>Privacy policy</h1>
<p>Last update: %s</p>
%s
</section>
</main>
</body>
</html>
""" % (SITE, DATE[0], FR, DATE[1], EN)
