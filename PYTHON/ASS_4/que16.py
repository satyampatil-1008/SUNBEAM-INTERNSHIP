#Write a program to find common elements between two lists.

list1 = [10, 20, 30, 40, 50]
list2 = [20, 40, 60, 80, 10]
list3 = []

for i in list1:
    if i in list2:
        list3.append(i)

print("Common Elements:", list3) 
