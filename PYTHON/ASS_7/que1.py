#Create a class Person with attributes: name and age. Create an object and print its details.


class Person:
    def __init__(self,name:str,age:int):
        self.__name=name
        self.__age=age

    def print_record(self):
        print(f"Name of Person = {self.__name}")
        print(f"Age = {self.__age}")

p1=Person('Satyam',22)
p1.print_record()