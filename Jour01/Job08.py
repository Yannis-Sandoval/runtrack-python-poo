# Job 8

import math

class Cercle():
    def __init__(self,rayon):
        self.rayon = rayon

    def changerRayon(self,nouveaurayon):
        self.rayon = nouveaurayon

    def afficherInfos(self):
        print(f"Rayon : {self.rayon}")
        print(f"Diamètre : {self.rayon*2}")
        print(f"Circonférence : {self.rayon*2*math.pi}")
        print(f"Aire : {self.rayon*self.rayon*math.pi}")

    def circonference(self):
        return self.rayon*2*math.pi

    def aire(self):
        return self.rayon*self.rayon*math.pi

    def diametre(self):
        return self.rayon*2

cercle1 = Cercle(4)
print("Cercle 1 :")
cercle1.afficherInfos()
print(f"Circonférence : {cercle1.circonference()}")
print(f"Aire : {cercle1.aire()}")
print(f"Diamètre : {cercle1.diametre()}")

print("")

cercle2 = Cercle(7)
print("Cercle 2 :")
cercle2.afficherInfos()
print(f"Circonférence : {cercle2.circonference()}")
print(f"Aire : {cercle2.aire()}")
print(f"Diamètre : {cercle2.diametre()}")
