from database import execute_query,execute_select_query
from flask import Flask,request

server=Flask(__name__)
@server.get('/')
def homepage():
    return "This Is HOMEPAGE"


@server.get('/data')
def getdata():
    query="SELECT * from smart_home;"
    logs=execute_select_query(query)
    return f"Data = {logs}"



@server.post('/data')
def postdata():
    temp=request.form.get('temp')
    query=f"INSERT INTO smart_home(temp)values('{temp}');"
    execute_query(query)
    return f"Data with temperature {temp} added successfully !!"


@server.put('/data')
def updatedata():
    query = f"update smart_home SET fan_status = TRUE,light_status=TRUE where temp > {30};"

    execute_query(query)
    return "FAN and LIGHT status Updated"


@server.delete('/data')
def deletedata():
    temp=request.form.get('temp')
    query=f"DELETE from smart_home WHERE temp > {temp}"
    execute_query(query)
    return f"Data having temperature above {temp} deleted.."

if __name__ == '__main__':
    server.run(host='0.0.0.0',port=5000,debug=True)
