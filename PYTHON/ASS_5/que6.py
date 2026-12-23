#6.Create a set of even numbers from 1 to 20 using a loop.

even_num=set()

for i in range(1,21,1):
    if i%2==0:
        even_num.add(i)
print(f"Even numbers from 1 to 20 = {even_num}")