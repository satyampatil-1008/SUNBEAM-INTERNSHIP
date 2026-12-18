#Write a program to create a new list containing only even numbers from an existing list.

list1=[11,22,33,44,55]
list2=list()
for i in range(0,5,1):
    
    if list1[i]%2==0:
        num=list1[i]
        list2.append(num)

print(f"{list2}")