# Write a function that takes three sides of a triangle and returns whether the triangle is valid

a=int(input("Enter side 1 :"))
b=int(input("Enter side 2 :"))
c=int(input("Enter side 3 :"))

def triangle(a,b,c):
    if a+b>c and a+c>b and b+c>a:
        return "Valid Triangle"
    else:
        return "Invalid Triangle"

res=triangle(a,b,c)
print(f"{res}")
