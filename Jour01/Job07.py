# Job 7

class Personnage:
    def __init__(self, x=0, y=0):
        self.x = x
        self.y = y
        print(f"Le personnage commence en {(self.x,self.y)}.")

    def gauche(self):
        self.x -= 1

    def droite(self):
        self.x += 1

    def haut(self):
        self.y += 1

    def bas(self):
        self.y -= 1
    
    def position(self):
        return (self.x, self.y)

personnage = Personnage()
personnage.gauche()
print(f"Le personnage se trouve maintenant en {personnage.position()}.")
personnage.haut()
print(f"Le personnage se trouve maintenant en {personnage.position()}.")
personnage.droite()
print(f"Le personnage se trouve maintenant en {personnage.position()}.")
personnage.bas()
print(f"Le personnage se trouve maintenant en {personnage.position()}.")
