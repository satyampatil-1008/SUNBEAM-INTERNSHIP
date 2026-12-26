#Create a class Calculator with methods:add(a, b)subtract(a, b)multiply(a, b)divide(a, b)


class Calculator:
    def __init__(self,a:int,b:int):
        self.__a = a
        self.__b = b

    def add(self,a:int,b:int):
        return a+b

    def sub(self,a:int,b:int):
        return a-b
    
    def mul(self,a:int,b:int):
        return a*b

    def div(self,a:int,b:int):
        return a/b

c1 = Calculator(10,20)
print(f"Addition = {c1.add(50,60)}")
print(f"Subtraction = {c1.sub(40,30)}")
print(f"Multiplication = {c1.mul(10,5)}")
print(f"Division = {c1.div(25,6)}")





