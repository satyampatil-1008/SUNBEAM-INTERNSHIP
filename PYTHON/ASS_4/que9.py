# Write a program to check whether a given number exists in a list.

list1=[10,20,30,40,50]

num=int(input("Enter number to check :"))
bool=False
for i in range(0,5,1):
    if num==list1[i]:
        print("Exist")
    else:
        bool=True

if bool:
    print("Not Exist")
        

