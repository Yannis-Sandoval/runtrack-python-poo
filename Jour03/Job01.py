# Jobs 1

class Ville:
    def __init__(self,nom,nbhabitant):
        self.__nom = nom
        self.__nbhabitants = nbhabitant

    def getNom(self):
        return self.__nom

    def getNbhabitant(self):
        return self.__nbhabitants

    def ajouterPopulation(self):
        self.__nbhabitants += 1

class Personne:
    def __init__(self,nom,age,ville):
        self.__nom = nom
        self.__age = age
        self.__ville = ville

    def getNom(self):
        return self.__nom

    def getAge(self):
        return self.__age

    def getVille(self):
        return self.__ville.getnom()

    def ajouterPopulation(self):
        self.__ville.ajouterPopulation()


ville1 = Ville("Paris",1000000)
print(f"La ville de {ville1.getnom()} possède {ville1.getnbhabitant()} habitants.")
ville2 = Ville("Marseille",861635)
print(f"La ville de {ville2.getnom()} possède {ville2.getnbhabitant()} habitants.")

pers1 = Personne("John",45,ville1)
print(f"{pers1.getnom()}, {pers1.getage()} ans, habitant à {pers1.getville()}")
ville1.ajouterPopulation()
print(f"La ville de {ville1.getnom()} possède maintenant {ville1.getnbhabitant()} habitants.")

pers2 = Personne("Myrtille",4,ville1)
print(f"{pers2.getnom()}, {pers2.getage()} ans, habitant à {pers2.getville()}")
ville1.ajouterPopulation()
print(f"La ville de {ville1.getnom()} possède maintenant {ville1.getnbhabitant()} habitants.")

pers3 = Personne("Chloé",18,ville2)
print(f"{pers3.getnom()}, {pers3.getage()} ans, habitant à {pers3.getville()}")
ville2.ajouterPopulation()
print(f"La ville de {ville2.getnom()} possède maintenant {ville2.getnbhabitant()} habitants.")
