import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",           # cambia si usas otro usuario
        password="",           # tu contraseña
        database="universidad_db"
    )