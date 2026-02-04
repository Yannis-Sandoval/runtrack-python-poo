# Jobs 4

class Student:
    def __init__(self, nom, prenom, id, credits=0):
        self.__nom = nom
        self.__prenom = prenom
        self.__id = id
        self.__credits = credits
        self.__level = self.__studentEval()

    def getnom(self):
        return self.__nom

    def getprenom(self):
        return self.__prenom

    def getcredits(self):
        return self.__credits
    
    def __setlevel(self):
        self.__level = self.__studentEval()

    def add_credits(self, ajout):
        if 0 < ajout:
            self.__credits += ajout
            self.__setlevel()

        else:
            print("Les points ajoutés doivent être supérieurs à 0.")
    
    def __studentEval(self):
        if self.__credits >= 90:
            return "Excellent"
        if self.__credits >= 80:
            return "Très bien"
        if self.__credits >= 70:
            return "Bien"
        if self.__credits >= 60:
            return "Passable"
        else:
            return "Insuffisant"

    def studentInfo(self):
        print(f"Nom : {self.__nom}")
        print(f"Prénom : {self.__prenom}")
        print(f"id : {self.__id}")
        print(f"Niveau : {self.__level}")

etudiant = Student("Doe","John",145)
etudiant.add_credits(-3)
etudiant.add_credits(10)
etudiant.add_credits(10)
etudiant.add_credits(10)
print(f"Le nombre de crédits de {etudiant.getprenom()} {etudiant.getnom()} est de {etudiant.getcredits} points")

etudiant.studentInfo()
etudiant.add_credits(30)
etudiant.studentInfo()
etudiant.add_credits(10)
etudiant.studentInfo()
etudiant.add_credits(10)
etudiant.studentInfo()
etudiant.add_credits(10)
etudiant.studentInfo()
etudiant.add_credits(10)