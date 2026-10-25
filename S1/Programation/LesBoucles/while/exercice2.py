saisi = input("Saisir oui ou non : ")
oui = "oui"
non = "non"
while saisi != oui and saisi != non:
    saisi = input("erreur de saisi reccomencez : ")
print("vous avez répoondu : ", saisi)