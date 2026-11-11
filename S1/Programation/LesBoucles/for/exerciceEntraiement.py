"""Exercice 3 : Emballage en cascade (// et % successifs)
Une usine doit emballer un stock de composants :
1 grande caisse contient 100 pièces.
1 carton contient 10 pièces.
Le reste est laissé en pièces individuelles.
Écris un programme qui demande un nombre total de pièces (ex: 257) et affiche :
Combien de grandes caisses complètes on peut remplir.
Combien de cartons complets on peut remplir avec ce qui reste.
Combien de pièces individuelles il reste à la fin.
Choisis celui que tu veux essayer de coder en premier et propose ton script !"""

nb = int(input("combien de pieces"))

Caisse = nb // 100
reste = nb % 100
carton = reste // 10
reste = reste % 10

print("nous avons besoin de", Caisse,"caisses ensuite ", carton, "cartons puis ", reste, "pieces seront placés individuellement.")




"""**Exercice : La Grille du Produit (Doubles boucles + Modulo)**

Écris un programme qui génère une grille de 6 lignes et 6 colonnes (avec `i` et `j` allant de 1 à 6).

* **Si** le produit de la ligne et de la colonne (`i * j`) est un nombre **pair** (c'est-à-dire si `(i * j) % 2 == 0`), 
affiche `"# "` sans passer à la ligne.
* **Sinon** (si le produit est impair), affiche `". "` sans passer à la ligne.
* N'oublie pas le saut de ligne `print()` après le cycle de chaque ligne !

À toi de jouer, propose-moi ton script !"""

for i in range(0,7):
    for j in range(0,7):
        if i*j % 2 == 0:
            print("#", end=" ")
        else:
            print(".",end=" ")
    print()