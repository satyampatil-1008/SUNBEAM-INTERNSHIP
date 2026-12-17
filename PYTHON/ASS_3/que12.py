# Write a function that takes a number and returns its factorial



num=int(input("Enter number :"))
def factorial(num):

    fact=1;
    i=1;
    for i in range(1,num+1,1):
        fact=fact*i
    return fact

res=factorial(num)
print(f"{num}! = {res}")
