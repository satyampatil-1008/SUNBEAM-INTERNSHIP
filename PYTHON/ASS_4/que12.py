#Write a program to create a new list containing only numbers greater than 10


list1=[8,9,10,11,12]
list2=list()
for i in range(0,5,1):
    
    if list1[i]>10:
        list2.append(list1[i])

print(f"{list2}")