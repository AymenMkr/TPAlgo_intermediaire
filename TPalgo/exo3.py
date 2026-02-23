tab = [10, 5, 8, 20, 15]


# On definit les deux plus grans nombres
max1 = tab[0] 
max2 = tab[0]

for n in tab:
    if n > max1:
        max2 = max1
        max1 = n
    elif n > max2 and n != max1:
        max2 = n

print("le deuxième plus grand :", max2)