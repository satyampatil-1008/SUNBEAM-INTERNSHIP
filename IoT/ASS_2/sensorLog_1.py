from database import execute_query


class SensorLog_1:
    def __init__(self,id:int,temp:int,humidity:int):
        self.__id=id
        self.__temp=temp
        self.__humidity=humidity

    def accept_data(self):
        self.__id=int(input("Enter Id :"))
        self.__temp=int(input("Enter Temp :"))
        self.__humidity=int(input("Enter Humidity :"))

    def display_data(self):
        print(f"Id = {self.__id} , Level = {self.__temp} , Humidity = {self.__humidity}")

    def add_data(self):
        self.accept_data()
        query = f"INSERT INTO sensor_readings(id,temp,humidity)values({self.__id},{self.__temp},{self.__humidity});"
        execute_query(query)
        