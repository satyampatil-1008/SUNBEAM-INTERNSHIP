#Use map() to create a new list containing the square of each number from a given list.

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

def fun1():

    square = lambda num : num**2

    square_list=list(map(square,numbers))

    print(f"Square List :{square_list}")
fun1()

print("_"*50)


#Use map() to convert a list of integers into a list of strings.
def fun2():

    str1= lambda s:str(s)
    str_list=list(map(str1,numbers))    
    print(f"String List :{str_list}")
fun2()


print("_"*50)
#Use map() to multiply each element of a list by 10.
def fun3():
    mul= lambda num : num*10
    mul_list=list(map(mul,numbers))
    print(f"Multiply by 10 list : :{mul_list}")
fun3()

print("_"*50)
#Given a list of temperatures in Celsius, use map() to convert them to Fahrenheit.
#Formula: F = (C × 9/5) + 32
def fun4():

    temp=lambda c:(c*9/5)+32

    temp_list=list(map(temp,numbers))
    print(f"Temp in F = {temp_list}")
fun4()


print("_"*50)
#Use map() to find the length of each string in a list of names.
def fun5():
    names=['Satyam','Prajakta','Rahul','Patil']

    len1 = lambda l :len(l)
    len_list=list(map(len1,names))
    print(f"Length of strings = {len_list}")
fun5() 


print("_"*50)
#Given two lists of numbers, use map() to create a new list containing the sum of corresponding elements.
def fun6():
    numbers1=[11,12,13,14,15,16,17,18,19,20]

    add = lambda numbers,numbers1:numbers+numbers1
    add_list = list(map(add,numbers,numbers1))
    print(f"Addition of two List = {add_list}")
fun6()


print("_"*50)
#Use map() to convert a list of strings to uppercase.
def fun7():
    names=['Satyam','Prajakta','Rahul','Patil']

    upper = lambda name : name.upper()

    upper_list=list(map(upper,names))

    print(f"Upper Case = {upper_list}")
fun7()


print("_"*50)
#Use map() to add 5 to every element in a list.
def fun8():
    add= lambda num : num+5
    add_list=list(map(add,numbers))
    print(f"Adding 5 to every Element : :{add_list}")
fun8()


print("_"*50)
#Use map() to calculate the cube of each number in a list.
def fun9():
    cube= lambda c : c**3
    cube_list=list(map(cube,numbers))
    print(f"Cube of each Element : :{cube_list}")
fun9()


print("_"*50)
#Given a list of prices, use map() to apply a 10% discount to each price.
def fun10():
    prices=[1000,1500,2500,5000,7500]

    discount = lambda d : d - (d*0.10)
    discount_list=list(map(discount,prices))
    print(f"Discount 10% = {discount_list}")
fun10()