import mysql.connector, json, datetime

conn = mysql.connector.connect(host="localhost", user="hospital_user", password="hospital123", database="hospital_db")
cursor = conn.cursor(dictionary=True)

tables = ["users","patients","doctors","appointments","prescriptions","lab_records","pharmacy","billing"]
data = {}

for t in tables:
    cursor.execute(f"SELECT * FROM {t}")
    rows = cursor.fetchall()
    for r in rows:
        for k,v in r.items():
            if isinstance(v, (datetime.date, datetime.time, datetime.datetime, datetime.timedelta)):
                r[k] = str(v)
            elif hasattr(v, '__float__'):
                try: r[k] = float(v)
                except: pass
    data[t] = rows
    print(t, len(rows))

with open("seed_data.json","w") as f:
    json.dump(data, f, indent=2)

print("Done - seed_data.json created")