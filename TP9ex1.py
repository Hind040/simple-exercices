L=["premiere ligne\n", "deuxieme ligne\n", "troisieme ligne"]
fichier1=open("monfichier.txt","w")

fichier1.writelines(L)
fichier1.close()
fichier1=open("monfichier.txt","r")
count=0
while True:
    count+=1
    line= fichier1.readline()
    if line =="":
        break
    print(line.strip())
fichier1.close()
