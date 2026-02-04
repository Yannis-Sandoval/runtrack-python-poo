# Jobs 6

class Commande:
    def __init__(self, nbcommande, plats={}, statut="En cours"):
        self.__nbcommande = nbcommande
        self.__plats = plats
        self.__statut = statut
        self.__commande = self.getcommande()

    def getnbcommande(self):
        return self.getcommande()["nbcommande"]

    def getplats(self):
        return self.getcommande()["plats"]

    def addplats(self, nouveauplats,prix):
        self.__plats[nouveauplats] = prix

    def getstatut(self):
        return self.getcommande()["statut"]

    def annulercommance(self):
        self.__statut = "Annulée"

    def terminercommande(self):
        self.__statut = "Terminée"

    def __getprixtotal(self):
        prix = 0
        for key in self.getplats():
            prix += self.getplats()[key]
        return prix
    
    def __getTVA(self):
        return self.__getprixtotal() * 0.1

    def getprixfinal(self):
        return self.__getprixtotal() + self.__getTVA()

    def getcommande(self):
        return {
            "nbcommande": f"{self.__nbcommande}",
            "plats": self.__plats,
            "statut": f"{self.__statut}"
            }
    
    def displaycommande(self):
        print(f"Commande n°{self.getnbcommande()}")
        for key in self.getplats():
            print(f"{key} : {self.getplats()[key]}€")
        print(f"Prix total : {self.__getprixtotal()}")
        print(f"TVA : {self.__getTVA():.2f}€")
        print(f"Prix final : {self.getprixfinal()}€")


commande = Commande(1)
print(commande.getcommande())
commande.addplats("ye",12)
print(commande.getcommande())
commande.addplats("yo",16)
print(commande.getcommande())
commande.displaycommande()