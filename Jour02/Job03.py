# Jobs 3

class Livre:
    def __init__(self, titre, auteur, nbpages, disponible=True):
        self.__titre = titre
        self.__auteur = auteur
        self.__nbpages = nbpages
        self.__disponible = disponible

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

    def verification(self):
        if self.__disponible == True:
            return True
        else:
            return False
        
    def emprunter(self):
        if self.verification() == True:
            self.__disponible = False
        else:
            print("Le livre n'est pas disponible.")

    def rendre(self):
        if self.verification() == False:
            self.__disponible = True
        else:
            print("Le livre a déjà été rendu.")


livre = Livre("Un Livre","Auteur",5)
if livre.verification() == True:
    print("Le livre est disponible.")
else:
    print("Le livre n'est pas disponible")

livre.emprunter()
if livre.verification() == True:
    print("Le livre est toujours disponible.")
else:
    print("Le livre n'est plus disponible")

livre.emprunter()

livre.rendre()
if livre.verification() == True:
    print("Le livre est de nouveau disponible.")
else:
    print("Le livre n'est toujours pas disponible")

livre.rendre()