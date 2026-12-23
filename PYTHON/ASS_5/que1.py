#. Student Information 
#Create a dictionary containing a student's name, age, roll number, and marks.
# Display all the details
# Update the student's marks. 
# Add a new key called grade. 


std_info={'name':"Satyam",'age':22,'roll_no':107,'marks':9.10}

print(f"Std Info :{std_info}")

print("-"*80)

std_info['marks']=9.85
print(" Updated marks -->")
print(f"Std Info :{std_info}")

print("-"*80)

print(" Grade -->")
std_info['grade']='A'
print(f"Std Info :{std_info}")
