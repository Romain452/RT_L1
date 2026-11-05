nb = int(input("Combien de fois ? "))
for i in range(nb):
    print("table de ", i)
    for j in range(0,10):
        print(j * i)