import mysql.connector
import os
from dotenv import load_dotenv
load_dotenv()

class conexion:
    def  __init__(self) -> None:
        self.user=os.getenv("DB_USER")
        self.host=os.getenv("DB_HOST")
        self.password=os.getenv("DB_PASSWORD")
        self.database=os.getenv("DB_NAME")

    def open(self):
        self.connect = mysql.connector.connect(
                                        host=self.host,
                                        user=self.user,
                                        password=self.password,
                                        database=self.database)
        return self.connect

    def close(self):
        self.connect.close()