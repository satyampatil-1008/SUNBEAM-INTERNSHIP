#Create a class Student with name.
#Create a class Classroom that stores a list of students.Add a method to display all student names.

class Student:
    def __init__(self,name:str):
        self.name=name

class Classroom(Student):
    def __init__(self, name):
        super().__init__(name)
        self.__students=[]

    def add_student(self,student):
        self.__students.append(student)

    def display(self):
        for st in self.__students:
            print(st.name)  

c= Classroom("Class B")
c.add_student(Student("Satyam"))
c.add_student(Student("Rahulkumar"))
c.add_student(Student("Patil"))
c.display()