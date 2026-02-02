# Jobs 3

class Operation:
    def __init__(self, nombre1=12, nombre2=3):
        self.nombre1 = nombre1
        self.nombre2 = nombre2
        print("Le nombre1 est",nombre1)
        print("Le nombre2 est",nombre2)
    
    def addition(self):
        addition = self.nombre1 + self.nombre2
        return (self.nombre1,self.nombre2,addition)

operation = Operation()
result = operation.addition()
print(f"{result[0]} + {result[1]} = {result[2]}")