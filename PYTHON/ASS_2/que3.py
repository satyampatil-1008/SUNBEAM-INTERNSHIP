#Write a function student_result(name, marks) that accepts student name and marks and 
#prints whether the student has passed. Consider marks ≥ 40 as passing. 

name=input("Enter student name :")
marks=int(input("Enter students marks :"))

def student_result(name, marks):
    if marks>=40:
        print("Student Passed.")
    else:
        print("Student FAILED.")

student_result(name, marks);

    