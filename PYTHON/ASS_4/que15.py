#. Write a program to remove all occurrences of a given element from a list

list1 = [10, 20, 30, 20, 40, 20, 50]
list2 = []

num = int(input("Enter element to remove: "))

for i in range(len(list1)):
    if list1[i] != num:
        list2.append(list1[i])

print("Original List:", list1)
print("Updated List:", list2)