entier = int(input("Quel total max ? "))
cpt = 0
somme = 0
while entier > somme:
    cpt += 1
    somme = cpt + somme
print("la somme de 1 à ",cpt,"est égal à : ", somme)