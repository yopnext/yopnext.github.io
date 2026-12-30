"""Guide « tableaux » (YopNext), langue : en. Mise en forme : voir outils/generer_site.py."""
TITRE = "Data tables in YopNext"
MENU = "Data tables"
SOUS_TITRE = "Guide · with screenshots"
DESCRIPTION = "Keep your monsters, weapons or shop prices in a table, then use them in the game with YopNext nodes."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ For YopNext, from version 304. The screenshots are in French."
PIED = "YopNext · Data tables"
BLOCS = [
 ('h2', "What it is for", 'but'),
 ('p', "A table keeps information in order: one row per monster, one column per feature (life, attack...). You change a number in one place, and the whole game follows. Very handy for enemies, weapons, a shop or a quiz."),
 ('img', 'tableaux_1.jpg', "YopNext's “Monsters” example: 5 monsters, 7 columns"),
 ('h2', "Creating a table", 'creer'),
 ('ol', [
  "Tap **{N:Outils}** → **{N:Tableaux de données...}**, then **{N:+ Nouveau tableau}**. To practise, tap **{N:Créer l'exemple « Monstres »}** instead.",
  "Tap the **+** at the top right to add a column. Give it a name and a kind: **{N:Texte}**, **{N:Nombre}** or **{N:Oui / Non}**.",
  "Tap **{N:+ Ajouter une ligne}**, at the bottom, for each monster or item.",
  "Tap a cell to write in it, then **{N:Terminé}** when everything is filled in.",
 ]),
 ('img', 'tableaux_2.jpg', "Tapping a column name: you change its name and kind, or delete it"),
 ('tip', "Tap the name of a row to copy it, move it up or down, or delete it."),
 ('h2', "Giving a monster its values", 'remplir'),
 ('p', "The simplest way: one node fills all the variables of the object at once."),
 ('ol', [
  "Choose your monster and give it object variables with **the same names as the columns**: “life”, “attack”. It is all explained in [Variables](guide:variables).",
  "Place the **{N:Remplir depuis le tableau}** node: choose the monster, the table, and write the name of the row.",
 ]),
 ('img', 'tableaux/{langue}/remplir.png', "The monster takes the life and attack of the Orc: 30 and 6"),
 ('tip', "Capital letters and accents do not matter: the “Life” column fills the “life” variable."),
 ('h2', "A random monster", 'hasard'),
 ('p', "Instead of the name, the row accepts a number: 1 is the first one. Tap the green diamond of **{N:Ligne}** and plug in **{N:Nombre au hasard}**."),
 ('img', 'tableaux/{langue}/hasard.png', "With 3 rows in the table: a number from 1 to 3"),
 ('h2', "Reading a single cell", 'lire'),
 ('p', "The green node **{N:Case du tableau}** gives one cell: write the row and the column. It plugs into any field of another node."),
 ('img', 'tableaux/{langue}/lire.png', "The “price” variable takes the price of the sword: 50"),
 ('h2', "Showing the whole table: a shop", 'liste'),
 ('p', "The **{N:Pour chaque ligne}** node does the same thing again for each row. You need the “Shop” table (Name, price) and a {N:Texte} object named “row”, placed off the screen: it is the model."),
 ('img', 'tableaux_3.jpg', "The result in the game: one line of text per item"),
 ('img', 'tableaux/{langue}/boutique.png', "The full recipe"),
 ('ol', [
  "**{N:Pour chaque ligne}**: the top output runs once per item.",
  "**{N:Créer une copie à}**: a copy of the text. **{N:Numéro en cours}** × -1 places it 1 metre lower each time.",
  "**{N:Modifier le texte}** of **{N:L'objet concerné}** (the copy): **{N:Élément en cours}** gives the name of the row, “Sword”.",
  "**{N:Ajouter au texte}**: **{N:Case du tableau}** adds its price.",
 ]),
 ('tip', "Add an item to the table: it appears in the shop, without touching the nodes."),
 ('h2', "If it does not work", 'souci'),
 ('ul', [
  "**The monster keeps its old values**: the variable does not have the same name as the column, or it is a game variable. You need a variable **of the object**.",
  "**Nothing happens, or it is empty**: the name of the row is not written as in the table. Watch out for spaces.",
  "**All the lines are in the same place**: plug the calculation into **Y**, not X.",
  "**I want to change a cell during the game**: a table does not change while playing. Copy the value into a variable, and change the variable.",
 ]),
 ('h2', "Going further", 'plus'),
 ('p', "In **{N:Exemples}**, open “The bestiary”: five monsters come out of a table, with their colour, size and cry. Read also [Variables](guide:variables)."),
]
