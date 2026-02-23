

# nombre de lignes
n = int(input("Entrez le nombre de lignes : "))

# nombre de colonnes
m = int(input("Entrez le nombre de colonnes : "))

# On vérifie que les nombres sont positifs
if n <= 0 or m <= 0:
    
    print("Erreur : n et m doivent être positifs")

else:
    
    # On crée une liste vide qui va contenir le tableau
    tableau = []

    # On crée les lignes
    for i in range(n):
        
        # On crée une ligne vide
        ligne = []
        
        # On ajoute m zéros dans la ligne
        for j in range(m):
            ligne.append(0)
        
        # On ajoute la ligne complète au tableau
        tableau.append(ligne)

    # On affiche le tableau
    print("Tableau obtenu :")
    for ligne in tableau:
        print(*ligne)
