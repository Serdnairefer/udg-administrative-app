import mysql.connector
import config as env

class conexion:
    def  __init__(self) -> None:
        self.user=env.DB_USER
        self.host=env.DB_HOST
        self.password=env.DB_PASSWORD
        self.database=env.DB_NAME

    def open(self):
        self.connect = mysql.connector.connect(
                                        host=self.host,
                                        user=self.user,
                                        password=self.password,
                                        database=self.database)
        return self.connect

    def close(self):
        self.connect.close()