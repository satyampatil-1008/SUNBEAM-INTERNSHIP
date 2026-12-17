# Write a function that takes three numbers and returns the largest number.

num1=int(input("Enter num1 :"))
num2=int(input("Enter num2 :"))
num3=int(input("Enter num3 :"))

def largest(num1,num2,num3):
    if num1>num2:
        if num1>num3:
            return num1
        else :
            return num3
    else:
        if num2>num3:
            return num2
        else:
            return num3

res=largest(num1,num2,num3)
print(f"Largest number is = {res}")


