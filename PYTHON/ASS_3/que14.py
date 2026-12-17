#Write a function that takes a number and returns the reverse of the number

def reverse():
    num=int(input("Enter the number :"))
    data=num
    rev=0
    while data>0:
        digit=data%10
        rev=rev*10+digit
        data=data//10
    return rev
res=reverse()
print(f"Reverse = {res}")
