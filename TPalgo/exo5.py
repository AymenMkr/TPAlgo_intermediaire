
nombre = int(input("Entrer un nombre : "))

# Tant que le nombre a plus d'un chiffre (C à dire >= 10) :
while nombre >= 10:
    # On remet la somme à 0
    somme = 0
    
    # On calcule la somme des chiffres :
    while nombre > 0:
        somme = somme + (nombre % 10)
        nombre = nombre // 10
    
    # On remplace le nombre par la somme obtenue :
    nombre = somme

# On affiche le résultat final
print("Résultat final :", nombre)