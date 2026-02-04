# Jobs 5

class Voiture:
    def __init__(self, marque, modele, annee, kilometrage, en_marche=False, reservoir=50):
        self.__marque = marque
        self.__modele = modele
        self.__annee = annee
        self.__kilometrage = kilometrage
        self.__en_marche = en_marche
        self.__reservoir = reservoir

    def getmarque(self):
        return self.__marque

    def setmarque(self, nouvellemarque):
        self.__marque = nouvellemarque

    def getmodele(self):
        return self.__modele

    def setmodele(self, nouveaumodele):
        self.__modele = nouveaumodele

    def getannee(self):
        return self.__annee

    def setannee(self, nouvelleannee):
        self.__annee = nouvelleannee

    def getkilometrage(self):
        return self.__kilometrage

    def setkilometrage(self, nouvellekilometrage):
        self.__kilometrage = nouvellekilometrage

    def demarrer(self):
        if self.__en_marche == False:
            if self.__verifier_plein() > 5:
                self.__en_marche = True
                print("La voiture est démarrée.")
            else:
                print("La voiture n'a pas assez d'essence pour démarrer.")
        else:
            print("La voiture est déjà en marche.")

    def arreter(self):
        if self.__en_marche == True:
            self.__en_marche = False
            print("La voiture est arrêtée.")
        else:
            print("La voiture est déjà éteinte.")

    def getreservoir(self):
        return self.__verifier_plein()

    def __verifier_plein(self):
        return self.__reservoir
    
    def utilisation_voiture(self,perte):
        if perte > 0:
            if self.__verifier_plein() >= perte:
                self.__reservoir -= perte
            else:
                print("La voiture n'a pas assez d'essence pour cette consommation.")
        else:
            print("Le nombre doit être supérieur à 0.")

    def faire_le_plein(self,ajout):
        if ajout > 0:
            self.__reservoir += ajout
        else:
            print("Le nombre doit être supérieur à 0.")

voiture = Voiture("Ford","Bully",1985,37281)
print(f"Marque : {voiture.getmarque()}")
print(f"Modèle : {voiture.getmodele()}")
print(f"Année : {voiture.getannee()}")
print(f"Kilométrage : {voiture.getkilometrage()}")
print(f"Plein : {voiture.getreservoir()}L")

voiture.setmarque("Nick")
voiture.setmodele("Nook")
voiture.setannee("2002")
voiture.setkilometrage("1342132")
voiture.faire_le_plein(-4)
voiture.faire_le_plein(34)

print(f"Nouvelle marque : {voiture.getmarque()}")
print(f"Nouveau modèle : {voiture.getmodele()}")
print(f"Nouvelle année : {voiture.getannee()}")
print(f"Nouveau kilométrage : {voiture.getkilometrage()}")
print(f"Nouveau plein : {voiture.getreservoir()}L")

voiture.demarrer()
voiture.demarrer()
voiture.arreter()
voiture.arreter()
voiture.utilisation_voiture(-5)
voiture.utilisation_voiture(50)
print(f"Nouveau plein : {voiture.getreservoir()}L")
voiture.demarrer()
voiture.arreter()
voiture.utilisation_voiture(50)
voiture.utilisation_voiture(30)
print(f"Nouveau plein : {voiture.getreservoir()}L")
voiture.demarrer()
