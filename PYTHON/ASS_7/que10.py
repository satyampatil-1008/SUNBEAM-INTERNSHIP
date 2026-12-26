#Create a class Book with title and author.Add a method to display book details.

class Book:
    def __init__(self,title,author):
        self.__title=title
        self.__author=author

    def book_details(self):
        print(f"Book Title = {self.__title}")
        print(f"Author = {self.__author}")

b1=Book('C Programming','Dennis Retchie')
b1.book_details()