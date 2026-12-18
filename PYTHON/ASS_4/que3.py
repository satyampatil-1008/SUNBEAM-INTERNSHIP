# Write a program to find the sum of all elements in a list.

list1=[10,20,30,40,50]
sum=0

print(f"{list1}")
for i in range(0,5,1):
    #print(f"{list1[i]}")
    sum=sum+list1[i]

print(f"Sum of List Elements : {sum}")