#Create a class Teacher with name.
#Create a class Course that is associated with a Teacher.Display course and teacher details.

class Teacher:
    def __init__(self,name:str):
        self.__name=name

    def display_name(self):
        print(f"Name of Teacher = {self.__name}")

class Course(Teacher):
    def __init__(self, name,course_name:str):
        super().__init__(name)
        self.__course_name=course_name

    def display_course(self):
        super().display_name()
        print(f"Cource Name = {self.__course_name}")

c1=Course('Kharat Mam','Verilog HDL')
c1.display_course()