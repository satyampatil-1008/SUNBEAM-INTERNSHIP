#Write a program to count the frequency of a given element in a list.

list1=[1,2,3,2,1]

num=int(input("Enter number to check :"))
count=0
for i in range(0,5,1):
    if num==list1[i]:
        count+=1

print(f"Number {num} occured {count} times.")