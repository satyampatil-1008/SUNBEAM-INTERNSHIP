call=int(input("Enter number of calls :"))
bill=None

if call <= 100:
    bill=200
    print(f"Your total bill for {call} calls = Rs.{bill}")
elif call < 150 :
    c = call - 100
    bill =( 0.60 * c)+200
    print(f"Your total bill for {call} calls = Rs.{bill}")
elif call < 200 :
    c = call - 100
    bill =( 0.50 * c)+200
else :
    c = call - 100
    bill = (c * 0.40)+200
    print(f"Your total bill for {call} calls = Rs.{bill}")

