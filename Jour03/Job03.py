# Jobs 3

class Tache:
    def __init__(self,titre,description,statut="À faire"):
        self.titre = titre
        self.description = description
        self.statut = statut

    def getTitre(self):
        return self.titre

    def getDescription(self):
        return self.description

    def getStatut(self):
        return self.statut
    
    def setStatut(self,nouveaustatut):
        self.statut = nouveaustatut


class ListeDeTaches:
    def __init__(self,taches=[]):
        self.taches = taches

    def verifierDansListe(self,tache):
        if tache in self.taches:
            return True
        else:
            print(f"{tache} ne se trouve pas dans la liste de tâches.")
            return False

    def ajouterTache(self,tache):
        self.taches += [tache]
        print(f"{tache.getTitre()} ajouté à la liste de tâche.")

    def supprimerTache(self,tache):
        if self.verifierDansListe(tache) == True:
            self.taches.remove(tache)
            print(f"{tache.getTitre()} enlevé de la liste de tâches.")

    def marquerCommeFinie(self,tache):
        if self.verifierDansListe(tache) == True:
            tache.setStatut("Terminée")
            print(f"La tâche {tache.getTitre()} est maintenant terminée.")

    def afficherListe(self):
        listedetaches = []
        for tache in self.taches:
            listedetaches += [[tache.getTitre(),tache.getDescription(),tache.getStatut()]]
        return listedetaches

    def filtrerListe(self):
        listeafaire = []
        for tache in self.taches:
            if tache.getStatut() == "À faire":
                listeafaire += [[tache.getTitre(),tache.getDescription()]]
        listetermine = []
        for tache in self.taches:
            if tache.getStatut() == "Terminée":
                listetermine += [[tache.getTitre(),tache.getDescription()]]
        return [listeafaire,listetermine]
    

tache1 = Tache("Ménage","Nettoyer le sol")
tache2 = Tache("Vaisselle","Essuyer et ranger la vaisselle")
tache3 = Tache("Ranger chambre","Balayer le sol et ranger le bureau")
tache4 = Tache("Miroirs","Nettoyer les miroirs")

liste = ListeDeTaches()
liste.ajouterTache(tache1)
liste.ajouterTache(tache2)
liste.ajouterTache(tache3)
print("")
print(f"Liste de tâches : {liste.afficherListe()}")
print("")
liste.ajouterTache(tache4)
print("")
print(f"Liste de tâches : {liste.afficherListe()}")
print("")
liste.supprimerTache(tache2)
print("")
print(f"Liste de tâches : {liste.afficherListe()}")

print("")

liste.marquerCommeFinie(tache1)
liste.marquerCommeFinie(tache4)
print("")
print(f"Liste de tâches à faire : {liste.filtrerListe()[0]}")
print(f"Liste de tâches terminées : {liste.filtrerListe()[1]}")
