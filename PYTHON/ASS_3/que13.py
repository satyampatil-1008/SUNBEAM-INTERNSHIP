# Write a function that takes a number and returns the count of digits in the number

def count():
    num=int(input("Enter the number :"))
    count=0
    data=num
    while data>0:
        data=int(data/10)
        count=count+1

    return count

res=count()
print(f"Number of digits = {res}")

