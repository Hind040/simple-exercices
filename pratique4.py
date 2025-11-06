def calcul_moyenne():
    nb= int(input("combien de nombre voulez vous saisir  ? :"))
    somme = 0
    for i in range (nb):
        nombre=int(input(f"entrer le nombre{i+1}:"))
        somme += nombre
    moyenne = somme / nb
    return moyenne    
print (" la moyenne des nombres  est:",calcul_moyenne())