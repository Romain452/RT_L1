ligne = int(input("Entrer le nombre de lignes : "))
for i in range(0, ligne+1):
    for j in range(0,i+1):
        print(j, end="")
    print()