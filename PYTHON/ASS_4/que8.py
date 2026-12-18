#Write a program to count positive and negative numbers in a list.

list1=[1,2,-3,4,-5]
pos=0
neg=0
for i in range(0,5,1):
    if list1[i]>0:
        pos+=1
    else:
        neg+=1

print(f"Positive no. count :{pos}")
print(f"Negative no. count :{neg}")
