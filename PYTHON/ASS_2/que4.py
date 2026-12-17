def calculate_salary():
    basic_salary=int(input("Enter your Salary :"))
    HRA=basic_salary*0.20
    DA=basic_salary*0.10
    gross_salary=basic_salary+HRA+DA

    if gross_salary>50000:
        bonus=gross_salary*0.05
    else:
        bonus=gross_salary*0.02

    print(f"Salary = Rs.{basic_salary}")
    print(f"Gross Salary = Rs.{gross_salary}")
    print(f"Bonus = Rs.{bonus}")
    print(f"Final Salary = Rs.{gross_salary+bonus}")
calculate_salary()
