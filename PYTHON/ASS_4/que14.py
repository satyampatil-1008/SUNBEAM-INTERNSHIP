# Write a program to copy elements from one list to another using a loop

list1=[8,9,10,11,12]
list2=list()
for i in range(0,5,1):
    list2.append(list1[i])

print(f"{list2}")