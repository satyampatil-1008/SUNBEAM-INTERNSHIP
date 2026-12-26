#Create a class Car with attributes: brand and model.Add a method to display car details.

class Car:
    def __init__(self,brand:str,model:str):
        self.__brand=brand
        self.__model=model

    def print_record(self):
        print(f"Brand of Car = {self.__brand}")
        print(f"Age = {self.__model}")

p1=Car('Mahindra','Thar ROXX')
p1.print_record()