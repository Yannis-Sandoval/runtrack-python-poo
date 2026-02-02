# Job 9

class Produit:
    def __init__(self,nom,prixHT,TVA):
        self.nom = nom
        self.prixHT = prixHT
        self.TVA = TVA

    def CalculerPrixTTC(self):
        return self.prixHT+self.TVA
    
    def afficher(self):
        return (self.nom, self.prixHT, self.TVA)
    
    def changerNom(self,nouveaunom):
        self.nom = nouveaunom

    def changerPrix(self,nouveauprix):
        self.prixHT = nouveauprix
    
    def afficherNom(self):
        return self.nom
    
    def afficherPrix(self):
        return self.prixHT
    
    def afficherTVA(self):
        return self.TVA

# Produit 1

produit1 = Produit("Eco+",4.50,2)
print(f"Produit 1 : {produit1.afficher()}.")
print(f"Le prix total de {produit1.afficherNom()} est de {produit1.CalculerPrixTTC()}.")
print(f"Le nouveau nom de {produit1.afficherNom()} est ", end= "")
produit1.changerNom("Elo-")
print(f"{produit1.afficherNom()}.")
print(f"Le nouveau nom de {produit1.afficherNom()} est de ", end="")
produit1.changerPrix(3.50)
print(f"{produit1.afficherPrix()}.")
print(f"Le nouveau prix total de {produit1.afficherNom()} est de ", end="")
produit1.CalculerPrixTTC()
print(f"{produit1.afficherPrix()}.")
print(f"La TVA reste de {produit1.afficherTVA()}.")

print("")

# Produit 2

produit2 = Produit("BigDaddy",5.25,3)
print(f"Produit 2 : {produit2.afficher()}.")
print(f"Le prix total de {produit2.afficherNom()} est de {produit2.CalculerPrixTTC()}.")
print(f"Le nouveau nom de {produit2.afficherNom()} est ", end= "")
produit2.changerNom("SmallPapa")
print(f"{produit2.afficherNom()}.")
print(f"Le nouveau nom de {produit2.afficherNom()} est de ", end="")
produit2.changerPrix(7.50)
print(f"{produit2.afficherPrix()}.")
print(f"Le nouveau prix total de {produit2.afficherNom()} est de ", end="")
produit2.CalculerPrixTTC()
print(f"{produit2.afficherPrix()}.")
print(f"La TVA reste de {produit2.afficherTVA()}.")

print("")

# Produit 3

produit3 = Produit("Jiraya",34,6)
print(f"Produit 3 : {produit3.afficher()}.")
print(f"Le prix total de {produit3.afficherNom()} est de {produit3.CalculerPrixTTC()}.")
print(f"Le nouveau nom de {produit3.afficherNom()} est ", end= "")
produit3.changerNom("Ded")
print(f"{produit3.afficherNom()}.")
print(f"Le nouveau nom de {produit3.afficherNom()} est de ", end="")
produit3.changerPrix(40.01)
print(f"{produit3.afficherPrix()}.")
print(f"Le nouveau prix total de {produit3.afficherNom()} est de ", end="")
produit3.CalculerPrixTTC()
print(f"{produit3.afficherPrix()}.")
print(f"La TVA reste de {produit3.afficherTVA()}.")