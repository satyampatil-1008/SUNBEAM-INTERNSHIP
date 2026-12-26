#Create a class Student with name and marks.Add a method to display student details.

class Student:
    def __init__(self,name:str,marks:int):
        self.__name=name
        self.__marks=marks

    def print_record(self):
        print(f"Name of Student = {self.__name}")
        print(f"Marks = {self.__marks}")

p1=Student('Satyam',90)
p1.print_record()
