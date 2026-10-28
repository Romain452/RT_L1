duree = int(input("Quelle durée en secondes ? "))
jours = duree // 86400
reste = duree % 84400
heure = duree // 3600
minutes = duree // 60
print(jours, heure, minutes, reste)