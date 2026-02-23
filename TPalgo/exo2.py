
un_mot = input("Mot : ")

inverse_du_mot = un_mot[::-1]  # l'inverse du mot (slicing)

if un_mot == inverse_du_mot:
    print("Palindrome")
else:
    print("Pas palindrome")