def supprimer_doublons(L):
    L_sans_doublons = []
    for i in L:
        if i not in L_sans_doublons:
            L_sans_doublons.append(i)
    return L_sans_doublons
L = [1, 2, 3, 2, 4, 1, 5]
resultat = supprimer_doublons(L)
print("Liste sans doublons :", resultat)
 
 
 
L = [1, 2, 3, 2, 4, 1, 5]
new_L = list(set(L))
print(new_L)
