class Produit:
    def __init__(self,name,brand,model,price,capacity):
        self.n=name
        self.b=brand
        self.m=model
        self.p=price
        self.c=capacity
    def afficher (self): 
        print(f'le nom du premier produit: {self.n} \n la marque du premier produit: {self.b} \n le modele du premier produit: {self.m} \n le prix du premier produit: {self.p} DH \n la capacité du premier produit: {self.c} GO')

class laptop(Produit):
    def __init__(self, name, brand, model, price, capacity):
        super().__init__(name, brand, model, price, capacity)
        
class Ipad(Produit):
    def __init__(self, name, brand, model, price, capacity, color):
        super().__init__(name, brand, model, price, capacity)  
        self.co=color
    def afficher(self):
        print(f'la couleur du produit est : {self.co}')
        return super().afficher()         

prod1=Produit("telephone","samsung","galaxy S25",10000,128)
prod2=Produit("laptop","macbook","APPLE MACBOOK PRO M4 14 POUCES", 21999, 512)
prod3=Produit("Ipad","apple","")
prod1.afficher()
prod2.afficher()