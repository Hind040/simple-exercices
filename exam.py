algo
var:
    ch:chaine de caractere 
    c: caractere
    o:entier 
    i: Entier
fonction inverser(x:chaine):chaine de caractere
var
r: chaine de caractere
debut
r=" "
pour i de long(x) à 1 pas (-1) Faire 
r := r + x[i]
fin pour
retourner r
debut:
    repeter
     ecrire("saisir une chaine de caractere :")
        lire(ch)
    jusqu'à long ch>=4 et long <=15   
    ecrire("saisir un mot C :")
    lire(c)
       o:=0
    pour i de 1 a long(ch) Faire
        si ch[i]:= c alors
         o:=o+1
         fin si 
         fin Pour
   Ecrire ("le caratere",c," apparait",o ,"fois")      
   position :=-1
pour i de 1 a long(ch) Faire
     si ch[i] :=c alors
     position :=-1
     fin Si 
     fin pour
     si position :=i alors
          ecrire("la premiere occurence de ", c," est à la position", position)
        Sinon 
     ecrire("le caractere", c,"n'existe pas dans la chaine")
     fin si 
         
         hello 
         
         
         
        