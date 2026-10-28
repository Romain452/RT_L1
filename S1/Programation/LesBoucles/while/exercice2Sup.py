chiffre = int(input("Quel chifre ? "))

while chiffre != 0:
    a = chiffre % 10
    n = chiffre // 10
    g = chiffre // 100
    print(g,n,a)