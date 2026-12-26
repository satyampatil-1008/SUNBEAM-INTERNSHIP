#Create a class Rectangle with length and width.Add a method to calculate and return the area.

class Rectangle:
    def __init__(self,length:int,width:int):
        self.__length=length
        self.__width=width

    def cal_area(self):
        area=self.__length*self.__width
        return area

rec=Rectangle(10,20)
area=rec.cal_area()
print(f"Area of Rectangle = {area}")