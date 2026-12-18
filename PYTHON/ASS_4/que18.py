#Write a program to remove duplicate elements from a list
list1 = [10, 20, 30, 20, 40, 10, 50]
list2 = []

for i in list1:
    if i not in list2:
        list2.append(i)

print("List after removing duplicates:", list2)