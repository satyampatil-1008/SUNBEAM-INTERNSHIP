# Write a function that takes age as input and returns whether the person is eligible to vote

age=int(input("Enter age of the Voter :"))

def voting(age):
    if age<18:
        print("Sorry, You are not Eligible for Voting")
        print(f"      Wait for more {18-age} years")
    else:
        print("Eligible for Voting..!")

voting(age)
