#. Tuple Creation 
# - Create a tuple containing 10 numbers. 
# - Display the first and last elements.
# - Display the tuple in reverse order.
# - Find its length. 

tp=(1,2,3,4,5,6,7,8,9,10)

#tp0=tp.index(1,0)


print(f"First Element = {tp[0]}")
print(f"Last Element = {tp[9]}")

print(f"Reversed Tuple = {tuple(reversed(tp))}")

print(f"Length of Tuple = {len(tp)}")