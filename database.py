import sqlite3

def get_connection():
    conn = sqlite3.connect("hospital.db", check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_connection()
    c = conn.cursor()
    c.executescript("""
    CREATE TABLE IF NOT EXISTS users (user_id INTEGER PRIMARY KEY AUTOINCREMENT, username TEXT UNIQUE, password TEXT, full_name TEXT, role TEXT, department TEXT);
    CREATE TABLE IF NOT EXISTS patients (patient_id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, age INTEGER, gender TEXT, phone TEXT, blood_group TEXT, address TEXT, admission_date TEXT, status TEXT DEFAULT 'Admitted');
    CREATE TABLE IF NOT EXISTS doctors (doctor_id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, specialization TEXT, phone TEXT, email TEXT, experience INTEGER, consultation_fee REAL);
    CREATE TABLE IF NOT EXISTS appointments (appointment_id INTEGER PRIMARY KEY AUTOINCREMENT, patient_id INTEGER, doctor_id INTEGER, appointment_date TEXT, appointment_time TEXT, reason TEXT, status TEXT DEFAULT 'Scheduled');
    CREATE TABLE IF NOT EXISTS prescriptions (prescription_id INTEGER PRIMARY KEY AUTOINCREMENT, patient_id INTEGER, doctor_id INTEGER, medicine TEXT, dosage TEXT, duration TEXT, prescription_date TEXT);
    CREATE TABLE IF NOT EXISTS lab_records (lab_id INTEGER PRIMARY KEY AUTOINCREMENT, patient_id INTEGER, test_name TEXT, result TEXT, test_date TEXT, cost REAL);
    CREATE TABLE IF NOT EXISTS pharmacy (medicine_id INTEGER PRIMARY KEY AUTOINCREMENT, medicine_name TEXT, stock INTEGER, price REAL, expiry_date TEXT);
    CREATE TABLE IF NOT EXISTS billing (bill_id INTEGER PRIMARY KEY AUTOINCREMENT, patient_id INTEGER, total_amount REAL, paid_amount REAL, bill_date TEXT, payment_status TEXT);
    """)
    users = [
        ("admin","admin123","Admin","Admin","Administration"),
        ("reception","reception123","Receptionist","Receptionist","Reception"),
        ("doctor","doctor123","Doctor","Doctor","Medical"),
        ("lab","lab123","Lab Technician","Lab Technician","Laboratory"),
        ("pharmacy","pharmacy123","Pharmacist","Pharmacist","Pharmacy"),
        ("billing","billing123","Billing Staff","Billing Staff","Billing"),
    ]
    c.executemany("INSERT OR IGNORE INTO users (username,password,full_name,role,department) VALUES (?,?,?,?,?)", users)
    conn.commit()
    conn.close()

def fix_query(query):
    return query.replace("%s", "?").replace("CURDATE()", "date('now')")

def run_query(query, values=None):
    init_db()
    conn = get_connection()
    conn.execute(fix_query(query), values or ())
    conn.commit()
    conn.close()

def fetch_data(query, values=None):
    init_db()
    conn = get_connection()
    cur = conn.execute(fix_query(query), values or ())
    data = [dict(row) for row in cur.fetchall()]
    conn.close()
    return data