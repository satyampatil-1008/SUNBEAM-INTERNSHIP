#Create a class Battery with capacity.
#Create a class Mobile that contains a Battery object.Display mobile and battery details.

class Battery:
    def __init__(self,capacity):
        self.__capacity=capacity

    def display_capacity(self):
        print(f"Capacity = {self.__capacity} mah")

class Mobile(Battery):
    def __init__(self, capacity,mobile):
        super().__init__(capacity)
        self.__mobile=mobile

    def display_mobile(self):
        print(f"Mobile = {self.__mobile}")
        super().display_capacity()

m1=Mobile(6000,'VIVO S2')
m1.display_mobile()
