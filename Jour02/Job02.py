# Jobs 2

class Livre:
    def __init__(self, titre, auteur, nbpages):
        self.__titre = titre
        self.__auteur = auteur
        self.__nbpages = nbpages

    def gettitre(self):
        return self.__titre
    
    def settitre(self,nouveautitre):
        self.__titre = nouveautitre

    def getauteur(self):
        return self.__auteur
    
    def setauteur(self,nouvelauteur):
        self.__auteur = nouvelauteur

    def getnbpages(self):
        return self.__nbpages
    
    def setnbpages(self,nouveaunbpages):
        if nouveaunbpages % 1 == 0 and 0 < nouveaunbpages:
            self.__nbpages = nouveaunbpages
        else:
            print("Erreur, le nombre entré doit être un entier positif.")


livre = Livre("Un Livre","Auteur",5)
print(f"Titre : {livre.gettitre()}")
print(f"Largeur : {livre.getauteur()}")
print(f"Lareur : {livre.getnbpages()}")
livre.settitre("Un autre Livre")
livre.setauteur("Un autre Auteur")
livre.setnbpages(-8)
livre.setnbpages(15.23)
livre.setnbpages(22)
print(f"Nouveau titre : {livre.gettitre()}")
print(f"Nouvel auteur : {livre.getauteur()}")
print(f"Nouveau nombre de pages : {livre.getnbpages()}")