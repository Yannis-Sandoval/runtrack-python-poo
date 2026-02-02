# Job 4

class Personne:
    def __init__(self, nom, prenom):
        self.nom = nom
        self.prenom = prenom  
    
    def SePresenter(self):
        return f"{self.prenom} {self.nom}"

personne1 = Personne("Doe","John")
print(f"Je suis {personne1.SePresenter()}")
personne2 = Personne("Dupond","Jean")
print(f"Je suis {personne2.SePresenter()}")
