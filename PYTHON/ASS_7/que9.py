#Create a class Counter with a value starting at 0.Add methods to:increment decrement display value

class Counter:
    def __init__(self, value=0):
        self.__value = value

    def incr(self):
        self.__value += 1
        print("Counter Incremented..")

    def decr(self):
        self.__value -= 1
        print("Counter Decremented..")

    def display(self):
        print(f"Value = {self.__value}")


c = Counter()

choice = -1

while choice != 0:
    print("\n0. Exit")
    print("1. Increment")
    print("2. Decrement")
    print("3. Display value")

    choice = int(input("Enter your choice: "))

    match choice:
        case 1:
            c.incr()
        case 2:
            c.decr()
        case 3:
            c.display()
        case 0:
            print("Exiting...")
        case _:
            print("Invalid choice!")