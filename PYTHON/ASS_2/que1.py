#Q1. Write a function show_details() that accepts name, age, and city as arguments. 
#Display all details. 
#If age is less than 18, print "Minor". 
#If age is between 18 and 59, print "Adult". 
#If age is 60 or above, print "Senior Citizen". 
#Convert the city name to uppercase before displaying it.

def show_details():
    name=input("Enter Name :")
    age=int(input("Enter Age :"))
    city=input("Enter City :")

    print(f"Name :{name} , Age :{age} , City :{city}")

    if age<18:
        print("Minor")
    elif age>18 and age<59:
        print("Adult")
    else:
        print("Senior Citizen")

    upper=city.upper()
    print(f"{upper}")
show_details()