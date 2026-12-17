# Write a function that takes a number and returns whether it is a palindrome.

def palindrome():
    num=int(input("Enter the number :"))
    data=num
    rev=0
    while data>0:
        digit=data%10
        rev=rev*10+digit
        data=data//10
    if rev==num:
        return "PALINDROME"
    else:
        return "NOT A PALINDROME"

res=palindrome()
print(f"{res} number")