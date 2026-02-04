# Jobs 1

class Rectangle:
    def __init__(self, longueur, largeur):
        self.longueur = longueur
        self.largeur = largeur

    def getlongueur(self):
        return self.longueur
    
    def setlongueur(self,nouvellelongueur):
        self.longueur = nouvellelongueur

    def getlargeur(self):
        return self.largeur
    
    def setlargeur(self,nouvellelargeur):
        self.largeur = nouvellelargeur


rectangle = Rectangle(10,5)
print(f"Longueur : {rectangle.getlongueur()}")
print(f"Largeur : {rectangle.getlargeur()}")
rectangle.setlongueur(8)
rectangle.setlargeur(4)
print(f"Nouvelle longueur : {rectangle.getlongueur()}")
print(f"Nouvelle largeur : {rectangle.getlargeur()}")
