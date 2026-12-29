from sensorLog import SensorLog
from database import execute_select_query

ob =SensorLog(0,0)
ob.add_data()
query = "SELECT * FROM sensor_reading"
log = execute_select_query(query)
print("Data = ",log)

print("*"*50)

query="SELECT level from sensor_reading WHERE level > 200;"
value = execute_select_query(query)

print(f"Threshold level above 200 = {value}")


print("*"*50)
query="SELECT * from sensor_reading ORDER BY id ASC;"
asc=execute_select_query(query)
print(f"ID in Ascending Order = {asc}")
