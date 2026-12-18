import mysql.connector
from mysql.connector import Error

def get_connection():
    try:
        conn = mysql.connector.connect(
            host = "localhost",
            user = "zuzu",
            password = "zuzU@124UU",
            database = "flaskdb"
        )
        return conn
    except:
        print("Mysql connection error")
        return None
