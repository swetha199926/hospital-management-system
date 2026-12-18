import mysql.connector

def get_connection():
    conn = mysql.connector.connect(
        host="localhost",
        user="hospital_user",
        password="hospital123",
        database="hospital_db"
    )
    return conn

def run_query(query, values=None):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(query, values or ())
    conn.commit()
    conn.close()

def fetch_data(query, values=None):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute(query, values or ())
    data = cursor.fetchall()
    conn.close()
    return data