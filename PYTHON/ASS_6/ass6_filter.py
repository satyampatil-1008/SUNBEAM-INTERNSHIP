numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

#Use filter() to create a list of even numbers from a given list.

def fun1():

    even_num = lambda num : num%2==0
    even_list = list(filter(even_num,numbers))
    print(f"Even numbers list = {even_list}")
fun1()


print("-"*50)
#Use filter() to create a list of odd numbers from a given list.

def fun2():

    odd_num = lambda num : num%2!=0
    odd_list = list(filter(odd_num,numbers))
    print(f"Even numbers list = {odd_list}")
fun2()


print("-"*50)
#Use filter() to extract numbers greater than 50 from a list.

numbers1=[45,47,49,50,51,53,55,57,65,75,80]
def fun3():

    num = lambda n : n>50
    num_list=list(filter(num,numbers1))
    print(f"Even numbers list = {num_list}")
fun3()


print("-"*50)
#Given a list of strings, use filter() to keep only strings with length greater than 4.

def fun4():
    names=['Satyam','Prajakta','Rahul','Patil','Ram','Sham']

    len1 = lambda l :len(l)>4
    len_list=list(filter(len1,names))
    print(f"Length of strings greater than 4 = {len_list}")
fun4()


print("-"*50)
#Use filter() to extract positive numbers from a list.

def fun5():
    num = lambda n : n%2==0
    num_list=list(filter(num,numbers))
    print(f"Positive numbers list = {num_list}")
fun5()


print("-"*50)
#Use filter() to remove empty strings from a list.

def fun6():
    names=['Satyam','Prajakta','','Rahul','Patil','Ram','Sham','']

    len1 = lambda l :len(l)>0
    len_list=list(filter(len1,names))
    print(f"Removed empty strings = {len_list}")
    
fun6()


print("-"*50)
#Given a list of numbers, use filter() to keep only multiples of 5.

def fun7():
    num = lambda n : n%5==0
    num_list=list(filter(num,numbers1))
    print(f"Multiple of 5 = {num_list}")
fun7()


print("-"*50)
#From a list of numbers, use filter() to select even numbers, then use map() to square them.

def fun8():

    even= lambda num : num%2==0
    even_list=list(filter(even,numbers))
    print(f"Even List = {even_list}")

    square = lambda num : num**2
    square_list = list(map(square,even_list))
    print(f"Square of even numbers = {square_list}")
fun8()


print("-"*50)
#From a list of strings, use filter() to select strings longer than 3 characters, then use 
#map() to convert them to uppercase.

def fun9():
    names=['Satyam','Prajakta','Rahul','Patil','Ram','Sham','Om']
    len1 = lambda l :len(l)>3
    len_list=list(filter(len1,names))
    print(f"Length of strings greater than 3= {len_list}")

    upper=lambda l : l.upper()
    upper_list=list(map(upper,len_list))
    print(f"Upper List = {upper_list}")
fun9()


print("-"*50)
#Given a list of numbers, use filter() to select numbers greater than 10, then use 
#map() to double them

def fun10():

    num1=[7,8,9,10,11,12,13,14]

    greater=lambda n : n>10
    greater_list=list(filter(greater,num1))
    print(f"Greater than 10 ={greater_list}")

    double= lambda n : n*2
    double_list=list(map(double,greater_list))
    print(f"Double List = {double_list}")
fun10()
print("-"*50)