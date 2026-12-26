#Create a class Circle with radius.Add a method to calculate the area.

class Circle:
    def __init__(self,radius:int):
        self.__radius=radius

    def cal_area(self):
        area=self.__radius*self.__radius*3.142
        return area

rec=Circle(5)
area=rec.cal_area()
print(f"Area of Circle = {area}")