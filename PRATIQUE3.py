nombre=int(input("entrer un nombre :"))   
def pair_ou_impair (nombre):
    if nombre % 2 == 0:
        print("le nombre est pair ")
    elif nombre %2 != 0:
        print("le nombre est impair ")     
pair_ou_impair(nombre)