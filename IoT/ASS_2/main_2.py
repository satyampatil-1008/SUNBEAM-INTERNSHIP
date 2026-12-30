from database import execute_query,execute_select_query
from flask import Flask,request

server=Flask(__name__)


@server.get('/')
def homepage():
    return "Welcome To HomePage.."

@server.route('/data', methods=['GET','POST','PUT','DELETE'])
def CRUD():
    if request.method == 'GET':
        query="SELECT * FROM moisture;"
        logs=execute_select_query(query)
        return f"Moisture Data Present = {logs}"

    elif request.method == 'POST':
        level = request.form.get('level')
        query=f"INSERT INTO moisture(level)values({level});"
        execute_query(query)
        return f"Moisture level {level} added.."
       

    elif request.method == 'PUT':
        id=request.form.get('id')
        query=f"UPDATE moisture SET level=50 WHERE ID = {id};"
        execute_query(query)
        return f"Moisture level for id {id} updated.."


    elif request.method == 'DELETE':
        id=request.form.get('id')
        query=f"DELETE FROM moisture WHERE id = {id};"
        execute_query(query)
        return f"Data with id {id} deleted.."

if __name__ == '__main__':
    server.run(host='0.0.0.0',port=5000,debug=True)
