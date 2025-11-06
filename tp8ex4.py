L=[1,2,3,4,5]
r = sum(L)
print("r=",r)

def calcul_somme():
    L = [1, 2, 3, 4, 5]
    somme = 0
    for i in L:
        somme += i 
    return somme
print("la somme des élèments de la liste est :", calcul_somme())