somme = int(input("argent sur le compte : "))
for i in range(1,25):
    somme += 120
    somme -= 75
    somme = somme * 1.01
    print("mois",i, "somme : ", round(somme, 2))
