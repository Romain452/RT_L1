inf = int(input("Quelle borne inf ? > 0 ? "))
sup = int(input("Quelle borne sup ? > 0 ? "))
total = 0
for i in range(inf, sup+1):
    total += i
print(total)