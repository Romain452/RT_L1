temps = 0
cycle = 2

for j in range(cycle):
    print("début du cycle ",j+1)

    for i in range(1,4):
        temps +=1
        print("Seconde ", temps, "vert")
    
    for i in range(1):
        temps +=1
        print("Seconde ",temps, "orange")

    for i in range(1,4):
        temps +=1
        print("Seconde",temps, "rouge")
    print("fin du cycle", j+1)
    temps = 0