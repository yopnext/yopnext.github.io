"""Guide « La grille aimantée (2D) » (YopNext), langue : de. Mise en forme : voir outils/generer_site.py. Traduit par Claude, PAS RELU."""
TITRE = "Das Fangraster in 2D in YopNext"
MENU = "Das Fangraster (2D)"
SOUS_TITRE = "Anleitung · mit Screenshots"
DESCRIPTION = "Zeige in YopNext ein Raster über deiner 2D-Szene: Plattformen, Fallen und Kulissen rasten Kante an Kante ein, ohne Lücke. Größe, Farbe und Anfang sind einstellbar."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Für YopNext, ab Version 310."
PIED = "YopNext · Das Fangraster (2D)"
BLOCS = [
 ('h2', "Wozu das gut ist", 'but'),
 ('p', "In einer 2D-Szene hilft das Fangraster, Objekte gerade und Kante an Kante zu setzen: Plattformen, Böden, Fallen, Kisten. Im Spiel ist es nie zu sehen."),

 ('h2', "Das Raster einschalten", 'allumer'),
 ('img', 'grille2d_1.jpg', "Das Raster ist an, mit seinem Fenster: Der Raster-Knopf ist blau"),
 ('ol', [
  "Öffne eine 2D-Szene und tippe oben auf den Raster-Knopf neben **{N:Déplacer}**. Er wird blau und das Fenster öffnet sich.",
  "Tippe auf ein Objekt, um es auszuwählen. Das Fenster zeigt, wie viele Felder es belegt.",
  "Ziehe es: Es rastet im nächsten Feld ein.",
 ]),
 ('tip', "Das Einschalten verschiebt nichts. Das Kreuz schließt das Fenster, aber das Raster bleibt an: Tippe auf den Raster-Knopf, um das Fenster wieder zu sehen, und noch einmal zum Ausschalten."),

 ('h2', "Setzen, duplizieren, vergrößern", 'poser'),
 ('ul', [
  "**Ziehen**: Der Platz, an dem das Objekt landet, wird blau angezeigt. Unten steht es immer auf einer Linie: Eine kleine Kiste berührt wirklich den Boden.",
  "**{N:Dupliquer}**: Die Kopie kommt direkt daneben, an den ersten freien Platz.",
  "**An einem Griff ziehen**: Die Kante hält an einer Linie, die gegenüberliegende bewegt sich nicht.",
  "**Ein Objekt hinzufügen**: Es kommt schon in einem Feld an.",
 ]),
 ('img', 'grille2d_2.jpg', "Während der Bewegung ist das Feld blau"),
 ('img', 'grille2d_3.jpg', "Eine Plattform, zweimal dupliziert: keine Lücke"),

 ('h2', "Die Feldgröße wählen", 'taille'),
 ('ul', [
  "**−** und **+**, oder schreibe eine Zahl in **{N:Cases (px)}**. 100 Pixel sind 1 Meter: Der Spielbildschirm hat dann 16 × 9 Felder.",
  "**{N:Comme l'objet}**: Die Felder bekommen die Größe des gewählten Objekts.",
  "**{N:Coller l'objet}**: setzt das gewählte Objekt ins nächste Feld. Praktisch für ein schon begonnenes Level.",
  "**{N:Voir}** und **{N:Aimanter}** sind getrennt: Du kannst das Raster sehen, ohne dass Objekte einrasten.",
 ]),
 ('tip', "Um ein ganzes Level mit dem Finger zu füllen, lies [Eine Kulisse malen (2D)](guide:pinceau-2d)."),

 ('h2', "Die anderen Einstellungen", 'reglages'),
 ('img', 'grille2d_4.jpg', "Tippe auf {N:Plus...}, um alles zu sehen"),
 ('ul', [
  "**{N:Cases carrées}**: Schalte es aus, um Breite und Höhe getrennt zu wählen.",
  "**{N:Couleur}**, **{N:Visibilité}** und **{N:Épaisseur}**: damit du das Raster auf deiner Kulisse gut siehst.",
  "**{N:Devant les objets}** oder **{N:Derrière les objets}**: wo das Raster gezeichnet wird.",
  "**{N:Au centre}**: ein Feld in der Mitte der Szene, wie die Felder des Nodes **{N:Placer sur la case}**. **{N:À l'objet}**: Das Raster beginnt am gewählten Objekt.",
  "**{N:Le dessin}**: Der leere Rand um ein Bild zählt nicht. **{N:Toute l'image}**: Er zählt.",
 ]),

 ('h2', "Wenn es nicht klappt", 'souci'),
 ('ul', [
  "**Das Objekt ragt aus seinem Feld**: Seine Größe ist keine ganze Zahl von Feldern. Ziehe an einem Griff oder tippe auf **{N:Comme l'objet}**.",
  "**Zwischen zwei Bildern bleibt eine Lücke**: Wähle unter **{N:Plus...}** **{N:Le dessin}**.",
  "**Beim Vergrößern passt nur eine Seite**: Das Objekt behält seine Proportionen. Schalte die Kette neben **{N:Largeur, hauteur}** aus.",
  "**Die Griffe rasten nicht ein**: Das Objekt ist schräg gedreht.",
 ]),
 ('p', "In 3D hat das Raster auch Stockwerke, einen Pinsel und ein Rechteck: Lies [Bauen mit dem Raster (3D)](guide:grille)."),
]
