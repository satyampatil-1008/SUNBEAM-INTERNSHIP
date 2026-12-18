#Write a program to find the second largest element in a list

list1 = [10, 50, 30, 90, 40]

largest = list1[0]
second = list1[0]

for i in list1:
    if i > largest:
        second = largest
        largest = i
    elif i > second and i != largest:
        second = i

print("Second Largest Element:", second)