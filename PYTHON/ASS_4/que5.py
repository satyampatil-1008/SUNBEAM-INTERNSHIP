#Write a program to find the smallest element in a list without using min().

list1=[60,20,30,40,50]

print(f"{list1}")

k=list1[0]
for i in range(1,5,1):
    if k<list1[i]:
        min=k
    else:
        k=list1[i]

print(f"Max number : {min}")
