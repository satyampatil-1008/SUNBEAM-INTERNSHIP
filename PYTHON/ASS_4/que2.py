# Write a program to find the length of a list without using len()

list1=[10,20,30,40]
count=0
for i in list1:
    print(f"{list1[i]}")
    count+=1
print(f"Length of list = {count}")