#Write a function that takes marks as input and returns the grade:
#A B C
#for marks >= 90
#for marks >= 75
#for marks >= 50
#F
#otherwise

print("--- Enter Marks of Student Obtained ---")
s1=int(input("Enter subject 1 marks :"))
s2=int(input("Enter subject 2 marks :"))
s3=int(input("Enter subject 3 marks :"))

avg=(s1+s2+s3)/3

def grade_cal(avg):
    if avg>=90:
        print("Grade Obtained - 'A'")
    elif avg>=80 and avg<=89:
        print("Grade Obtained - 'B'")
    elif avg>=70 and avg<=79:
        print("Grade Obtained - 'C'")
    elif avg>=60 and avg<69:
        print("Grade Obtained - 'D'")
    else:
        print("Grade Obtained - 'F'")

res=grade_cal(avg)

