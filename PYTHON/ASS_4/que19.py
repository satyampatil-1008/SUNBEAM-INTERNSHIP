#Write a program to check whether a list is sorted in ascending order

list1 = [10, 20, 30, 40, 50]

flag = 0

for i in range(len(list1)-1):
    if list1[i] > list1[i+1]:
        flag = 1
        break

if flag == 0:
    print("List is sorted in ascending order")
else:
    print("List is not sorted in ascending order")