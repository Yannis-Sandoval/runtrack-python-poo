# Job 6

class Animal:
    def __init__(self, age=0, prenom=""):
        self.age = age
        self.prenom = prenom
        print(f"L'age de l'animal est de {self.age} ans.")

    def vieillir(self):
        self.age += 1
        return self.age

    def nommer(self,nouveauprenom):
        self.prenom = nouveauprenom
        return self.prenom

animal1 = Animal()
print(f"L'age de l'animal est maintenant de {animal1.vieillir()} ans.")
print(f"L'animal se nomme {animal1.nommer("Paul")}.")
