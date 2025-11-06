while True:
    n=int(input("enter un nombre entre 1 et 10"))

    while(n<1 or n>10):
     n=int(input("enter un nombre entre 1 et 10"))
    print("voulez vous ajouter un autre entier")
    if n!=1:
     r=int(input("taper 1 si oui"))
    break
cs50
