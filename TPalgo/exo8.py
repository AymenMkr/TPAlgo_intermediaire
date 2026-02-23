tableau = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

somme = 0
compteur = 0

for ligne in tableau:
    for nombre in ligne:
        somme = somme + nombre
        compteur = compteur + 1

moyenne = somme / compteur

print("Moyenne :", moyenne)
