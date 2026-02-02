# Job 5

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def afficherLesPoints(self):
        print(f"x = {self.x}")
        print(f"y = {self.y}")

    def afficherX(self):
        print(f"x = {self.x}")

    def afficherY(self):
        print(f"y = {self.y}")

    def changerX(self, nouveaux):
        self.x = nouveaux
        print(f"Maintenant x = {self.x}")

    def changerY(self, nouveauy):
        self.y = nouveauy
        print(f"Maintenant y = {self.y}")

coordinates = Point(14,22)
coordinates.afficherLesPoints()
coordinates.afficherX()
coordinates.afficherY()
coordinates.changerX(32)
coordinates.changerY(56)
