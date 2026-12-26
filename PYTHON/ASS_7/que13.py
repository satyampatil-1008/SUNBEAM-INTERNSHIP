#Create a class Address with city and state.
#Create a class Person that has an Address object.Display person and address details.

class Address:
    def __init__(self,city:str,state:str):
        self.__city=city
        self.__state=state

    def display_address(self):
        print(f"City = {self.__city}")
        print(f"State = {self.__state}")

class Person(Address):
    def __init__(self, city, state,name:str,number:int):
        super().__init__(city, state)
        self.__name=name
        self.__number=number

    def display_person(self):
        print(f"Name = {self.__name}")
        print(f"Number ={self.__number}")
        super().display_address()

P1=Person('Pune','Maharashtra','Sunbeam',7447277930)
P1.display_person()
        