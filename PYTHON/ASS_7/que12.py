#Create a class Author with name.
#Create a class Book that has an 
#Author object.Display book and author details.

class Author:
    def __init__(self,name):
        self.__name=name

    def display_name(self):
        print(f"Author Name : {self.__name}")

class Book(Author):
    def __init__(self, name,title,price):
        super().__init__(name) 
        self.__title=title
        self.__price=price

    def display_book(self):
        print(f"Book Title = {self.__title}")
        super().display_name()
        print(f"Price = {self.__price}")

#a1=Author('ss')
#a1.display_name()

b1=Book("James Bond","Harry Potter",1580)
b1.display_book()
            
