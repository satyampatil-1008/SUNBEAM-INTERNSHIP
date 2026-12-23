#4. Unique Student Attendance
#• Create two sets representing students attending classes on Monday and Tuesday.
#• Find students who attended both days. 
#• Find students who attended only Monday. 
#• Find students who attended only Tuesday. 

monday={'Satyam','Prajakta','Ritesh'}
tuesday={'Sahil','Arya','Ritesh'}

print(f"Attended both Days = {monday.intersection(tuesday)}")

print(f"Students Attended Only on MONDAY : {monday.difference(tuesday)}")
print(f"Students Attended Only on TUESDAY : {tuesday.difference(monday)}")
