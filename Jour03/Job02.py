# Jobs 2

class CompteBancaire:
    def __init__(self,nbcompte,nom,prenom,solde,decouvert):
        self.__nbcompte = nbcompte
        self.__nom = nom
        self.__prenom = prenom
        self.__solde = solde
        self.__decouvert = decouvert

    def getNbcompte(self):
        return self.__nbcompte

    def getNom(self):
        return self.__nom

    def getPrenom(self):
        return self.__prenom

    def getSolde(self):
        return self.__solde

    def getDecouvert(self):
        return self.__decouvert

    def afficher(self):
        print(f"N° du Compte : {self.getnbcompte()}")
        print(f"Nom : {self.getnom()}")
        print(f"Prénom : {self.getprenom()}")
    
    def afficherSolde(self):
        print(f"Solde de {self.getnom()} {self.getprenom()} : {self.getsolde()} ", end="")
        if self.getdecouvert() == True:
            print("avec découvert.")
        else:
            print("sans découvert")
    
    def versement(self,montant):
        if montant <= 0:
            print("Erreur, veuillez entrer un nombre positif")
            return False
        else:
            self.__solde += montant
            print(f"Versement de {montant} effectué.")
            return True
    
    def retrait(self,montant):
        if montant <= 0:
            print("Erreur, veuillez entrer un nombre positif")
            return False
        elif self.getdecouvert() == False:
            if montant > self.__solde:
                print("Erreur, vous n'avez pas assez de solde à retirer")
                return False
            else:
                self.__solde -= montant
                print(f"Retrait de {montant} effectué.")
                return True
        else:
            self.__solde -= montant
            print(f"Retrait de {montant} effectué.")
            return True

    def agios(self,penalite=2):
        if self.getsolde() < 0:
            self.__solde -= penalite
            print(f"Agios de {penalite} effectué sur la solde de {self.getnom()} {self.getprenom()}.")
        else:
            print(f"Agios non effectué sur la solde de {self.getnom()} {self.getprenom()}.")

    def virement(self,destinataire,montant):
        if self.retrait(montant) == True:
            destinataire.versement(montant)
            print(f"Virement de {montant} effectué du compte de {self.getnom()} {self.getprenom()} à celui de {destinataire.getnom()} {destinataire.getprenom()}")


compte1 = CompteBancaire(213,"Dupond","Jean",32,False)
compte1.afficher()
compte1.afficherSolde()
compte1.versement(-3)
compte1.versement(3)
compte1.afficherSolde()
compte1.retrait(0)
compte1.retrait(36)
compte1.retrait(4)
compte1.afficherSolde()

print("")

compte1.agios()
compte1.afficherSolde()

print("")

compte2 = CompteBancaire(423,"Bill","Boule",6,True)
compte2.afficher()
compte2.afficherSolde()
compte2.retrait(-4)
compte2.retrait(8)
compte2.afficherSolde()

print("")

compte2.agios()
compte2.afficherSolde()

print("")

compte1.virement(compte2,4)
compte1.afficherSolde()
compte2.afficherSolde()