temps = 0
cycles = 2

for cycle in range(cycles):
    print(f"Début: cycle {cycle}:")
    
    for seconde in range(1, 5):
        temps = temps + 1
        print(f"Seconde {temps} - Vert")
        
    for seconde in range(1, 2):
        temps = temps + 1
        print(f"Seconde {temps} - Orange")
        
    for seconde in range(1, 5):
        temps = temps + 1
        print(f"Seconde {temps} - Rouge")
        
    print(f"Fin: cycle {cycle}.")