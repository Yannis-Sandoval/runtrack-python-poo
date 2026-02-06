# Jobs 5

import random
import time

class Personnage:
    def __init__(self,nom,vie=5):
        self.nom = nom
        self.vie = vie

    def getNom(self):
        return self.nom

    def getVie(self):
        return self.vie
    
    def setVie(self,nouvellevie):
        self.vie = nouvellevie

    def attaquer(self,adversaire):
        degats = random.randint(1,4)
        print(f"{self.getNom()} attaque à {adversaire.getNom()}...")
        if random.randint(1,10) > 2:
            adversaire.perdreVie(degats)
        else:
            print("Mais rate son attaque !")

    def perdreVie(self,degats):
        self.vie -= degats
        print(f"et lui inflige {degats} de dégâts !")
        if self.getVie() < 0:
            self.setVie(0)
        print(f"{self.getNom()} tombe à {self.getVie()} points de vie.")


class Jeu(Personnage):
    def __init__(self):
        self.joueur1 = ""
        self.joueur2 = ""
        self.niveau = ""
        super().__init__("","")

    def choisirNiveau(self):
        print("Facile : 1")
        print("Moyen : 2")
        print("Difficile : 3")
        self.niveau = input("Veuillez choisir le niveau de difficulté : ")
        if self.niveau == "1":
            self.joueur1.setVie(5)
            self.joueur2.setVie(5)
        elif self.niveau == "2":
            self.joueur1.setVie(12)
            self.joueur2.setVie(12)
        elif self.niveau == "3":
            self.joueur1.setVie(20)
            self.joueur2.setVie(20)

    def afficherVies(self):
        print(f"{self.joueur1.getNom()} : {self.joueur1.getVie()} PV")
        print(f"{self.joueur2.getNom()} : {self.joueur2.getVie()} PV")

    def lancerJeu(self):
        self.joueur1 = Personnage(input("Veuillez entrer le nom du joueur 1 : "))
        self.joueur2 = Personnage(input("Veuillez entrer le nom du joueur 2 : "))
        self.choisirNiveau()
        self.__jeu()
        
    def __jeu(self):
        ordre = random.randint(1,2)
        if ordre == 1:
            print(f"Le {self.joueur1.getNom()} commence le combat")
        if ordre == 2:
            print(f"Le {self.joueur2.getNom()} commence le combat")
        time.sleep(2)
        print(f"{self.joueur1.getNom()} et {self.joueur2.getNom()} commencent avec {self.joueur1.getVie()} PV")
        time.sleep(1)
        while True:
            if ordre == 1:
                self.joueur1.attaquer(self.joueur2)
                time.sleep(1)
                if self.joueur2.getVie() == 0:
                    print(f"{self.joueur2.getNom()} est KO, victoire de {self.joueur1.getNom()}")
                    break
                self.afficherVies()
                time.sleep(2)
            self.joueur2.attaquer(self.joueur1)
            time.sleep(1)
            if self.joueur1.getVie() == 0:
                print(f"{self.joueur1.getNom()} est KO, victoire de {self.joueur2.getNom()}")
                break
            self.afficherVies()
            time.sleep(2)
            if ordre == 2:
                self.joueur1.attaquer(self.joueur2)
                time.sleep(1)
                if self.joueur2.getVie() == 0:
                    print(f"{self.joueur2.getNom()} est KO, victoire de {self.joueur1.getNom()}")
                    break
                self.afficherVies()
                time.sleep(2)


partie1 = Jeu()
partie1.lancerJeu()
