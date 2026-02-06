# Jobs 4

class Joueur:
    def __init__(self,nom,numero,position,nbbut,nbpasse,nbjaune,nbrouge):
        self.nom = nom
        self.numero = numero
        self.position = position
        self.nbbut = nbbut
        self.nbpasse = nbpasse
        self.nbjaune = nbjaune
        self.nbrouge = nbrouge

    def getNom(self):
        return self.nom

    def getNumero(self):
        return self.numero

    def getPosition(self):
        return self.position

    def getNbbut(self):
        return self.nbbut

    def getNbpasse(self):
        return self.nbpasse

    def getNbjaune(self):
        return self.nbjaune

    def getNbrouge(self):
        return self.nbrouge

    def marquerBut(self):
        self.nbbut += 1
        print(f"{self.nom} marque un but !")

    def effectuerPasseDecisive(self):
        self.nbpasse += 1
        print(f"{self.nom} fait une passe décisive !")

    def recevoirJaune(self):
        self.nbjaune += 1
        print(f"{self.nom} à fait une faute, il reçoit un carton jaune !")

    def recevoirRouge(self):
        self.nbrouge += 1
        print(f"{self.nom} reçoit un carton rouge et est expulsé !")

    def afficherStatistique(self):
        print(self.nom,self.numero,self.position,self.nbbut,self.nbpasse,self.nbjaune,self.nbrouge)


class Equipe:
    def __init__(self,nom,joueurs=[]):
        self.nom = nom
        self.joueurs = joueurs

    def getNom(self):
        return self.nom

    def verifierDansListe(self,joueur):
        if joueur in self.joueurs:
            return True
        else:
            print(f"{joueur} ne se trouve pas dans l'équipe {self.getNom()}'.")
            return False

    def ajouterJoueur(self,joueur):
        self.joueurs += [joueur]
        print(f"{joueur.getNom()} a été ajouté à l'équipe {self.getNom()}.")

    def afficherStatistiqueJoueurs(self):
        listejoueurs = []
        for joueur in self.joueurs:
            print(f"{joueur.getNom()}, N°{joueur.getNumero()}, {joueur.getPosition()}, {joueur.getNbbut()} buts et {joueur.getNbpasse()} passes décisives à son actif, {joueur.getNbjaune()} cartons jaunes et {joueur.getNbrouge()} cartons rouges reçu dans sa carrière.")
        return listejoueurs

    def majStatistiqueJoueur(self,joueur,action):
        if action == 1:
            joueur.marquerBut()
        if action == 2:
            joueur.effectuerPasseDecisive()
        if action == 3:
            joueur.recevoirJaune()
        if action == 4:
            joueur.recevoirRouge()


joueur1 = Joueur("Moreau",1,"Gardien",0,1,1,0)
joueur2 = Joueur("Lefèvre",3,"Défenseur",1,2,2,0)
joueur3 = Joueur("Durand",6,"Milieu",3,4,1,0)
joueur4 = Joueur("Roussel",9,"Attaquant",5,1,0,0)
joueur5 = Joueur("Bernard",11,"Ailier",2,3,1,1)
equipe1 = Equipe("Rouge")
equipe1.ajouterJoueur(joueur1)
equipe1.ajouterJoueur(joueur2)
equipe1.ajouterJoueur(joueur3)
equipe1.ajouterJoueur(joueur4)
equipe1.ajouterJoueur(joueur5)
print("")
print("Equipe Rouge :")
equipe1.afficherStatistiqueJoueurs()
pointsrouge = 0

print("")

joueur6 = Joueur("Martins",1,"Gardien",0,0,0,0)
joueur7 = Joueur("Garnier",4,"Défenseur",0,1,2,0)
joueur8 = Joueur("Petit",7,"Milieu",2,5,1,0)
joueur9 = Joueur("Lopez",10,"Attaquant",6,2,1,0)
joueur10 = Joueur("Nguyen",14,"Ailier",1,2,0,1)
equipe2 = Equipe("Bleu")
equipe2.ajouterJoueur(joueur6)
equipe2.ajouterJoueur(joueur7)
equipe2.ajouterJoueur(joueur8)
equipe2.ajouterJoueur(joueur9)
equipe2.ajouterJoueur(joueur10)
print("")
print("Equipe Bleu :")
equipe2.afficherStatistiqueJoueurs()
pointbleu = 0

print("")

print("Match :")
equipe1.majStatistiqueJoueur(joueur3,2) # Durand – passe décisive
equipe1.majStatistiqueJoueur(joueur4,1) # Roussel – but
pointsrouge += 1
equipe2.majStatistiqueJoueur(joueur8,2) # Petit – passe décisive
equipe2.majStatistiqueJoueur(joueur9,1) # Lopez – but
pointbleu += 1
equipe1.majStatistiqueJoueur(joueur2,3) # Lefèvre – carton jaune
equipe2.majStatistiqueJoueur(joueur10,2) # Nguyen – passe décisive
equipe2.majStatistiqueJoueur(joueur9,1) # Lopez – but
pointbleu += 1
equipe1.majStatistiqueJoueur(joueur5,3) # Bernard – carton jaune
equipe1.majStatistiqueJoueur(joueur3,1) # Durand – but
pointsrouge += 1

print("")

print("Mi-Temps")
print(f"Score : Rouge {pointsrouge} - {pointbleu} Bleu")
print("")
print("Nouvelles statistiques de l'équipe Rouge :")
equipe1.afficherStatistiqueJoueurs()
print("")
print("Nouvelles statistiques de l'équipe Bleu :")
equipe2.afficherStatistiqueJoueurs()

print("")

equipe2.majStatistiqueJoueur(joueur7,3) # Garnier – carton jaune
equipe2.majStatistiqueJoueur(joueur8,1) # Petit – but
pointbleu += 1
equipe1.majStatistiqueJoueur(joueur1,3) # Moreau – carton jaune
equipe1.majStatistiqueJoueur(joueur5,2) # Bernard – passe décisive
equipe1.majStatistiqueJoueur(joueur4,1) # Roussel – but
pointsrouge += 1
equipe2.majStatistiqueJoueur(joueur10,4) # Nguyen – carton rouge
equipe2.majStatistiqueJoueur(joueur9,3) # Lopez – carton jaune
equipe1.majStatistiqueJoueur(joueur3,2) # Durand – passe décisive
equipe1.majStatistiqueJoueur(joueur5,1) # Bernard – but
pointsrouge += 1

print("")

print("Fin de match")
print(f"Score : Rouge {pointsrouge} - {pointbleu} Bleu")
print("Victoire de l'équipe Rouge")
print("")
print("Nouvelles statistiques de l'équipe Rouge :")
equipe1.afficherStatistiqueJoueurs()
print("")
print("Nouvelles statistiques de l'équipe Bleu :")
equipe2.afficherStatistiqueJoueurs()
