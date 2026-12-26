#Create a class Engine with attribute power.
#Create a class Car that has an Engine object.Display car and engine details.

class Engine:
    def __init__(self,power):
        self.__power=power

    def display_engine(self):
        print(f"Power = {self.__power} nm")

class Car(Engine):
    def __init__(self, power,company:str,model:str):
        super().__init__(power)
        self.__company=company
        self.__model=model

    def display_car(self):
        super().display_engine()
        print(f"Company = {self.__company}")
        print(f"Model = {self.__model}")


c=Car(8,'Mahindra','Thar ROXX')
c.display_car()
        
        