from database import execute_query


class SensorLog:
    def __init__(self,id:int,level:int):
        self.__id=id
        self.__level=level

    def accept_data(self):
        self.__id=int(input("Enter Id :"))
        self.__level=int(input("Enter Level :"))

    def display_data(self):
        print(f"Id = {self.__id} , Level = {self.__level}")

    def add_data(self):
        self.accept_data()
        query = f"INSERT INTO sensor_reading(id,level)values({self.__id},{self.__level});"
        execute_query(query)
        