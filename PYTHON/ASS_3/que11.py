# Write a function that takes a number n and returns the sum of numbers from 1 to n.

n=int(input("Enter n value :"))

def sum(n):
    i=1
    sum=0
    for i in range(1,n+1,1):
        sum=sum+i
    return sum

res=sum(n)
print(f"Sum of 1 to {n} numbers is = {res}")
