# Write a program to count how many even numbers are present in a list.

list1=[1,2,3,4,5]
even=0
for i in range(0,5,1):
    if list1[i]%2==0:
        even+=1
print(f"Even numbers :{even}")
