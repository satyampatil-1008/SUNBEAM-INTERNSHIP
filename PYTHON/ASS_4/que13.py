# Write a program to reverse a list without using slicing or reverse().

list1=[1,2,3,4,5]
list2=list()

for i in range(-1, -6, -1):
    list2.append(list1[i])

print(f"Reversed List :{list2}")