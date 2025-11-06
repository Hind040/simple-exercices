thislist= ["apple","banana","cherry"]
print(thislist) 
print(thislist[1]) #afficher le premier élément de la liste
print(thislist[-3]) #afficher la valeur de la position -1 (cycle)
thislist1= ["apple","banana","cherry","orange","kiwi","melon","mango"]
print(thislist1[2:7]) #afficher les valeurs de la position 2 jusqu’à 5 (5 non inclus)


thislist= ["apple","banana","cherry"]
thislist[1] ="hind" #modifier la valeur de l’élément à la 1ère position
print(thislist)


thislist= ["apple", "banana", "cherry"]
for x in thislist: #parcourir des éléments de la liste
    print(x) #afficher la valeur de x qui correspond à un élément de la liste
    
    
    thislist= ["banana", "cherry"]
if "apple" in thislist: #vérifier si une chaine est un élément de la liste
    print("Yes, 'apple' is in the fruits list")
elif "apple" !=thislist:
    print("no,its hind ")


thislist= ["apple", "banana", "cherry", "strawberry", "blueberry", "grape"]
print(len(thislist)) # afficher la longueur d’une liste



thislist= ["apple", "banana", "cherry", "strawberry", "grape", "hind"]
thislist.append("oumaima") # ajouter l’élément ‘’orange’’ à la fin de la liste
print(thislist) # afficher ['apple', 'banana', 'cherry', 'orange']


thislist= ["apple", "banana", "cherry"]
thislist.insert(4, "orange") # insérer l’élément ‘’orange’’ à la deuxième position
print(thislist) # afficher les éléments de la liste ["apple", "orange " , "banana", "cherry " ]


thislist= ["apple", "banana", "cherry"]
thislist.pop()
thislist.pop()#supprimer le dernier élément de la liste qui est cherry
print(thislist)  # afficher les éléments de la liste ["apple", "banana " ]



thislist= ["apple", "banana", "cherry"]
del thislist[1] #supprimer l’élément se trouvant à la première position
del thislist[0]
print(thislist) # affiche ["banana", "cherry"]


list1 = ["a", "b" , "c"]
list2 = [1, 2, 3, 4, 5, 6, 7]
list3 = [50, 69, 47, 27]
list1.extend(list3)#fusionner le deux Listes Liste1 et Liste2
print(list1,list2,list3) #affiche ['a', 'b', 'c', 1, 2, 3] 

thislist= ["apple", "banana", "cherry"]
thislist.clear() #vider la liste
print(thislist) #afficher une liste vide []


thislist= ["apple", "banana", "cherry"]
thislist.reverse() #inverser la liste thislist
print(thislist) #afficher la liste inversée ['cherry', 'banana', 'apple']


thislist= ["banana", "cherry","apple"]
thislist.sort() #trier la liste thislist
print(thislist) #afficher la liste triée ['apple', 'banana', 'cherry']