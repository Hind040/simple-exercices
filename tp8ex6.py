def max_min(L):
    n=len(L)
    for i in range (n-2):
        for j in range (n-1):
            if L[j]> L[j+1]:
                t=L[j]
                L[j]=L[j+1]
                L[j+1]=t    
    return L[0],L[-1]
L = [5, 2, 9, 1]
resultat = max_min(L)
print( "min",L[0])
print ("max",L[-1])
print("le tableau triée est ", resultat)
