#Write a function that takes a year as input and returns whether it is a leap year.

year=int(input("Enter the year :"))

def leap_not_leap(year):
    if year%100==0:
        if year%400==0:
            return "Leap Year"
        else :
            return "Not a Leap year"
    else:
        if year%4==0:
            return "Leap Year"
        else:
            return "Not a Leap year"

res=leap_not_leap(year)
print(f"{year} is {res}")