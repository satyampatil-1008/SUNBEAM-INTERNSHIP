# Write a function that takes a number and returns:
#"Positive" if the number is positive
#"Negative" if the number is negative
#"Zero" if the number is zero

num=int(input("Enter number :"))

def number(num):
    if num>0:
        return "POSITIVE"
    elif num<0:
        return "NEGATIVE"
    else:
        return "ZERO"

res=number(num)
print(f"{num} is {res}")