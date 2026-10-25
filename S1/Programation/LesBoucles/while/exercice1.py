entier = int(input("Saisir un entier  : "))
entier1 = int(input("Saisir un entier plus grand que le premier : "))
while entier > entier1:
    entier1 = int(input("erreur de saisi reccomencez"))
print(entier1, "est bien >", entier)