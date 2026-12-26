#Create a class Temperature with a Celsius value.Add a method to convert it to Fahrenheit.

class Temperature:
    def __init__(self,cel):
        self.__cel=cel

    def fahrenheit(self):
        fah=(self.__cel*9/5)+32
        print(f"Temp in Fahrenheit = {fah}") 

temp=Temperature(50)
temp.fahrenheit()       