year=int(input("Enter the year :"))
if year%100==0:
    if year%400==0:
        print(f"{year} is Leap Year")
    else :
        print(f"{year} is not a Leap Year")
else:
    if year%4==0:
        print(f"{year} is Leap Year")
    else:
        print(f"{year} is not a Leap Year")
