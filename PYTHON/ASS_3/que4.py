# Write a function that takes the length and width of a rectangle and returns its area.

length=int(input("Enter length of rectangle :"))
breadth=int(input("Enter breadth of rectangle :"))

def area(length,breadth):

    return length*breadth

res=area(length,breadth)

print(f"Area of rectangle = {res}")
