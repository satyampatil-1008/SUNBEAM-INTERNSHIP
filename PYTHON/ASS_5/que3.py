#3. Student Marks Management System 
#• Store student names and their marks in a dictionary. 
#• Add new students. 
#• Search for a student. 
#• Update marks. 
#• Delete a student. 
#• Display the topper. 

student={'Satyam':9.10,'Prajakta':9.11,'Ritesh':7.9}

add_name=input("Enter name of std to add :")
marks=float(input("Enter marks :"))

student[add_name]=marks

print("-- Student Added --")
print(f"{student}")

print("*"*50)

name=input("Enter name of std to search :")

if name in student:
    print("---- Student Found ----")
    print(f"Name = {name} ; Marks= {student[name]}")
else:
    print("Student not found..")

print("*"*50)

name_marks=input("Enter Name of Student to update marks :")


if name_marks in student:
    mark=float(input("Enter Marks :"))
    student[name_marks]=mark
    print("Marks updated..")
    print(f"{student}")

else:
    print("No such student present , enter valid student name..")

print("*"*50)

name_delete=input("Enter Name of Student to delete :")

if name_delete in student:
    del student[name_delete]
    print("Student Deleted..")
    print(f"{student}")
else:
    print("Student not present to delete..")

print("*"*50)

max_value=0
for key, value in student.items():
    if value > max_value:
        max_value = value
        max_key = key

print("Topper Student ----")
print(f"Name : {key} ; Marks : {student[max_value]}")