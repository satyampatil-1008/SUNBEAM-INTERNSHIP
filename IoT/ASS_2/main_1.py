from sensorLog_1 import SensorLog_1
from database import execute_select_query
from flask import Flask


# ******** ASS_1 QUESTION 1 ********

ob =SensorLog_1(0,0,0)
#ob.add_data()

query="SELECT * FROM sensor_readings;"
log=execute_select_query(query)
print(log)

print("-"*80)
query="SELECT * FROM sensor_readings ORDER BY temp DESC;"
log=execute_select_query(query)
print("Temp in Descending Order : ",log)


#-------- Display Record On Web Server --------
server = Flask(__name__)

@server.get('/')
def homepage():
    return log

@server.get('/hello')
def hello():
    return "HELLO !"
server.run(host='0.0.0.0',port=4000,debug=True)
