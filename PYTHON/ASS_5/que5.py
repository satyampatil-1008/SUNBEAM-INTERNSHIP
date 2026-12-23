#5. Create a set of fruits. Add three new fruits and remove two existing fruits.

fruits={'Mango','Apple','Banana'}

print(f"{fruits}")

print("*"*50)

print("After Adding Three Fruits ----")
fruits.add('Grapes')
fruits.add('Papaya')
fruits.add('Guava')

print(f"{fruits}")
print("*"*50)

print("After removing Two Fruits ----")
fruits.remove('Guava')
fruits.remove('Apple')
print(f"{fruits}")
print("*"*50)