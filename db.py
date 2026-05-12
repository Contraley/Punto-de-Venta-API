import mysql.connector
from config import DB_CONFIG

# -----------------------------------------------
# Funcion para conectarse a la base de datos
# Usa mysql-connector-python para la conexion
# -----------------------------------------------
def get_connection():
    conexion = mysql.connector.connect(
        host=DB_CONFIG["host"],
        user=DB_CONFIG["user"],
        password=DB_CONFIG["password"],
        database=DB_CONFIG["database"]
    )
    return conexion