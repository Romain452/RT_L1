entier = int(input("saisir un entier > 1 : "))
n = entier - 1
while entier % n != 0:
    n -= 1
print(n)