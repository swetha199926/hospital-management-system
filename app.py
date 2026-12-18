
import streamlit as st
import pandas as pd
import plotly.express as px
from database import run_query, fetch_data

st.set_page_config(page_title="Hospital Management", page_icon="⚕️", layout="wide")
st.markdown("""
<style>
    /* Main background */
    .stApp { background-color: #f4f7fb; }
    
    /* Sidebar professional dark blue */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0f2a43 0%, #0e7490 100%);
    }
    section[data-testid="stSidebar"] * { color: white !important; }
    
    /* Headings */
    h1 { color: #0f2a43 !important; font-weight: 800 !important; }
    h2, h3 { color: #0e7490 !important; }
    
    /* Buttons */
    .stButton > button {
        background: linear-gradient(135deg, #0e7490, #0891b2);
        color: white !important;
        border: none;
        border-radius: 10px;
        padding: 10px 20px;
        font-weight: bold;
        width: 100%;
    }
    .stButton > button:hover {
        background: linear-gradient(135deg, #155e75, #0e7490);
        transform: translateY(-2px);
    }
    
    /* Tabs */
    .stTabs [data-baseweb="tab-list"] { gap: 10px; }
    .stTabs [data-baseweb="tab"] {
        background-color: white;
        border-radius: 10px;
        padding: 10px 20px;
        font-weight: bold;
    }
    
    /* Metric cards */
#  -------------
#     css
#  -------------  
    .card {
        background: white;
        padding: 22px;
        border-radius: 16px;
        text-align: center;
        box-shadow: 0 4px 16px rgba(15, 42, 67, 0.08);
        border-top: 5px solid #0e7490;
    }
    .card h3 { color: #64748b !important; margin: 0; font-size: 13px; letter-spacing: 1px; }
    .card h1 { color: #0f2a43 !important; margin: 8px 0; font-size: 36px; }
    .card p { color: #0e7490; margin: 0; font-size: 14px; font-weight: 600; }
    
    /* Only 2 colors alternating */
    .blue, .teal, .green { border-top: 5px solid #0e7490; }   /* Teal */
    .orange, .purple, .pink { border-top: 5px solid #0f2a43; } /* Navy Blue */    
</style>
""", unsafe_allow_html=True)
# -------------------------------------
#           LOGIN SYSTEM 
# -------------------------------------
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown("<br><br>", unsafe_allow_html=True)
        st.markdown("""
        <div style="background:white; padding:35px; border-radius:16px; 
                    box-shadow:0 4px 20px rgba(15,42,67,0.12); text-align:center;
                    border-top:6px solid #0e7490;">
            <h1 style="color:#0f2a43;">⚕️ MediCare</h1>
            <p style="color:#64748b;">Hospital Management System</p>
            <p style="color:#0e7490; font-weight:bold;">Admin Login</p>
        </div>
        """, unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)

        username = st.text_input("👤 Username")
        password = st.text_input("🔒 Password", type="password")

        if st.button("🔐 Login"):
            if username.strip().lower() == "admin" and password.strip() == "admin123":
                st.session_state.logged_in = True
                st.success("✅ Login Successful!")
                st.rerun()
            else:
                st.error("❌ Wrong Username or Password")
        
        st.info("Demo Login:  admin  /  admin123")
    st.stop()  # Stop here, don't show dashboard until login

# ---------- LOGIN END ----------

# ------------------------
#  sidebar
# ------------------------
st.sidebar.markdown("## ⚕️ MediCare")
st.sidebar.markdown("**Hospital Management System**")
st.sidebar.markdown("---")
# ----------------------------------------
#                 menu
# ----------------------------------------
menu = st.sidebar.radio("MAIN MENU", ["📊 Dashboard", "🧑 Patients", "👨‍⚕️ Doctors", "📅 Appointments", "💊 Prescriptions", "🧪 Laboratory", "💉 Pharmacy", "🧾 Billing & Discharge", "🔍 Patient Profile"])

st.sidebar.markdown("---")
st.sidebar.info("👨‍💼 Admin Panel\n\nVersion 1.0")
# -----------------------------------------------
#            Logout
# -----------------------------------------------
st.sidebar.markdown("---")
if st.sidebar.button("🚪 Logout"):
    st.session_state.logged_in = False
    st.rerun()
# -----------------------------------------------
#         dashboard  menu
# -----------------------------------------------
if menu == "📊 Dashboard":
    st.title("⚕️ MediCare Dashboard")
    st.markdown("Welcome back, Admin 👋  |  Here's what's happening in your hospital today.")
    st.markdown("---")

    total_patients = fetch_data("SELECT COUNT(*) as c FROM patients")[0]['c']
    admitted = fetch_data("SELECT COUNT(*) as c FROM patients WHERE status='Admitted'")[0]['c']
    total_doctors = fetch_data("SELECT COUNT(*) as c FROM doctors")[0]['c']
    today_app = fetch_data("SELECT COUNT(*) as c FROM appointments WHERE appointment_date=CURDATE()")[0]['c']
    revenue = fetch_data("SELECT IFNULL(SUM(paid_amount),0) as s FROM billing")[0]['s']
    low_stock = fetch_data("SELECT COUNT(*) as c FROM pharmacy WHERE stock < 10")[0]['c']

    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown(f'<div class="card blue"><h3>🧑 TOTAL PATIENTS</h3><h1>{total_patients}</h1><p>{admitted} Currently Admitted</p></div>', unsafe_allow_html=True)
    with col2:
        st.markdown(f'<div class="card teal"><h3>👨‍⚕️ TOTAL DOCTORS</h3><h1>{total_doctors}</h1><p>Available Specialists</p></div>', unsafe_allow_html=True)
    with col3:
        st.markdown(f'<div class="card orange"><h3>📅 TODAY APPOINTMENTS</h3><h1>{today_app}</h1><p>Scheduled for Today</p></div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    col4, col5, col6 = st.columns(3)
    with col4:
        st.markdown(f'<div class="card green"><h3>💰 TOTAL REVENUE</h3><h1>₹{revenue:,.0f}</h1><p>Collected Amount</p></div>', unsafe_allow_html=True)
    with col5:
        st.markdown(f'<div class="card purple"><h3>💉 PHARMACY ALERT</h3><h1>{low_stock}</h1><p>Medicines Low in Stock</p></div>', unsafe_allow_html=True)
    with col6:
        st.markdown(f'<div class="card pink"><h3>🏥 HOSPITAL STATUS</h3><h1>Active</h1><p>All Departments Open</p></div>', unsafe_allow_html=True)

    st.markdown("---")
    col_a, col_b = st.columns(2)

    with col_a:
        st.subheader("👨‍⚕️ Doctors by Specialization")
        data = fetch_data("SELECT specialization, COUNT(*) as count FROM doctors GROUP BY specialization")
        if data:
            fig = px.pie(pd.DataFrame(data), names='specialization', values='count', hole=0.45,
                         color_discrete_sequence=px.colors.qualitative.Set3)
            fig.update_layout(paper_bgcolor='rgba(0,0,0,0)')
            st.plotly_chart(fig, use_container_width=True)

    with col_b:
        st.subheader("🧑 Patients by Blood Group")
        data = fetch_data("SELECT blood_group, COUNT(*) as count FROM patients GROUP BY blood_group")
        if data:
            fig = px.bar(pd.DataFrame(data), x='blood_group', y='count', color='blood_group',
                         color_discrete_sequence=px.colors.qualitative.Pastel)
            fig.update_layout(paper_bgcolor='rgba(0,0,0,0)', showlegend=False)
            st.plotly_chart(fig, use_container_width=True)

    st.subheader("📅 Recent Appointments")
    recent = fetch_data("""SELECT p.name AS Patient, d.name AS Doctor, a.appointment_date AS Date,
                           a.appointment_time AS Time, a.status AS Status
                           FROM appointments a
                           JOIN patients p ON a.patient_id=p.patient_id
                           JOIN doctors d ON a.doctor_id=d.doctor_id
                           ORDER BY a.appointment_id DESC LIMIT 5""")
    if recent:
        st.dataframe(pd.DataFrame(recent), use_container_width=True, hide_index=True)
    else:
        st.info("No appointments yet")
# ----------------------------
#         Patients
# ----------------------------
elif menu == "🧑 Patients":
    st.title("🧑 Patient Management")

    tab1, tab2, tab3 = st.tabs(["➕ Add Patient", "👀 View & 🔍 Search", "✏️ Update / 🗑️ Delete"])

    with tab1:
        with st.form("add_patient"):
            name = st.text_input("Patient Name")
            age = st.number_input("Age", 0, 120)
            gender = st.selectbox("Gender", ["Male", "Female", "Other"])
            phone = st.text_input("Phone Number")
            blood = st.selectbox("Blood Group", ["A+","B+","O+","AB+","A-","B-","O-","AB-"])
            address = st.text_area("Address")
            
            if st.form_submit_button("➕ Register Patient"):
                if name == "" or phone == "":
                    st.error("⚠️ Name and Phone are required")
                else:
                    run_query(
                        "INSERT INTO patients (name, age, gender, phone, blood_group, address, admission_date) VALUES (%s,%s,%s,%s,%s,%s,CURDATE())",
                        (name, age, gender, phone, blood, address)
                    )
                    st.success("✅ Patient Registered Successfully!")

    with tab2:
        search = st.text_input("🔍 Search by Name or Phone")
        if search:
            data = fetch_data(
                "SELECT * FROM patients WHERE name LIKE %s OR phone LIKE %s",
                (f"%{search}%", f"%{search}%")
            )
        else:
            data = fetch_data("SELECT * FROM patients ORDER BY patient_id DESC")
        
        if data:
            df = pd.DataFrame(data)
            st.dataframe(df, use_container_width=True)
            st.download_button("⬇️ Download Patients CSV", df.to_csv(index=False), "patients.csv")
        else:
            st.warning("No patient found")

    with tab3:
        pid = st.number_input("Enter Patient ID", min_value=1, step=1)
        new_phone = st.text_input("New Phone Number")
        new_status = st.selectbox("Status", ["Admitted", "Discharged"])
        
        col1, col2 = st.columns(2)
        if col1.button("✏️ Update Patient"):
            run_query("UPDATE patients SET phone=%s, status=%s WHERE patient_id=%s",
                      (new_phone, new_status, pid))
            st.success("✅ Patient Updated!")
        
        if col2.button("🗑️ Delete Patient"):
            run_query("DELETE FROM patients WHERE patient_id=%s", (pid,))
            st.warning("🗑️ Patient Deleted!")
# ------------------------------------
#  Doctors
# ------------------------------------
elif menu == "👨‍⚕️ Doctors":
    st.title("👨‍⚕️ Doctor Management")

    tab1, tab2, tab3 = st.tabs(["➕ Add Doctor", "👀 View & 🔍 Search", "✏️ Update / 🗑️ Delete"])

    with tab1:
        with st.form("add_doctor"):
            name = st.text_input("Doctor Name")
            specialization = st.selectbox("Specialization", 
                ["Cardiologist","Neurologist","Orthopedic","Pediatrician","Dermatologist","General Physician","Gynecologist"])
            phone = st.text_input("Phone Number")
            email = st.text_input("Email")
            experience = st.number_input("Experience (Years)", 0, 50)
            fee = st.number_input("Consultation Fee ₹", 0, 5000)
            
            if st.form_submit_button("➕ Add Doctor"):
                if name == "":
                    st.error("⚠️ Doctor name required")
                else:
                    run_query(
                        "INSERT INTO doctors (name, specialization, phone, email, experience, consultation_fee) VALUES (%s,%s,%s,%s,%s,%s)",
                        (name, specialization, phone, email, experience, fee)
                    )
                    st.success("✅ Doctor Added Successfully!")

    with tab2:
        search = st.text_input("🔍 Search by Name or Specialization")
        if search:
            data = fetch_data(
                "SELECT * FROM doctors WHERE name LIKE %s OR specialization LIKE %s",
                (f"%{search}%", f"%{search}%")
            )
        else:
            data = fetch_data("SELECT * FROM doctors ORDER BY doctor_id DESC")
        
        if data:
            st.dataframe(pd.DataFrame(data), use_container_width=True)
        else:
            st.warning("No doctor found")

    with tab3:
        did = st.number_input("Enter Doctor ID", min_value=1, step=1)
        new_fee = st.number_input("New Consultation Fee ₹", 0, 5000)
        new_phone = st.text_input("New Phone Number")
        
        col1, col2 = st.columns(2)
        if col1.button("✏️ Update Doctor"):
            run_query("UPDATE doctors SET consultation_fee=%s, phone=%s WHERE doctor_id=%s",
                      (new_fee, new_phone, did))
            st.success("✅ Doctor Updated!")
        
        if col2.button("🗑️ Delete Doctor"):
            run_query("DELETE FROM doctors WHERE doctor_id=%s", (did,))
            st.warning("🗑️ Doctor Deleted!")
#----------------------------------------
#      Appointments
#----------------------------------------  
elif menu == "📅 Appointments":
        st.title("📅 Appointment Management")

        tab1, tab2, tab3 = st.tabs(["➕ Book Appointment", "👀 View & 🔍 Search", "✏️ Update / 🗑️ Delete"])

        with tab1:
           patients = fetch_data("SELECT patient_id, name FROM patients")
           doctors = fetch_data("SELECT doctor_id, name, specialization FROM doctors")

        if not patients or not doctors:
            st.warning("⚠️ Add at least 1 Patient and 1 Doctor first")
        else:
            patient_dict = {f"{p['name']} (ID:{p['patient_id']})": p['patient_id'] for p in patients}
            doctor_dict = {f"{d['name']} - {d['specialization']}": d['doctor_id'] for d in doctors}

            with st.form("book_appointment"):
                selected_patient = st.selectbox("Select Patient", list(patient_dict.keys()))
                selected_doctor = st.selectbox("Select Doctor", list(doctor_dict.keys()))
                date = st.date_input("Appointment Date")
                time = st.time_input("Appointment Time")
                reason = st.text_input("Reason / Problem")

                if st.form_submit_button("📅 Book Appointment"):
                    run_query(
                        "INSERT INTO appointments (patient_id, doctor_id, appointment_date, appointment_time, reason) VALUES (%s,%s,%s,%s,%s)",
                        (patient_dict[selected_patient], doctor_dict[selected_doctor], date, time, reason)
                    )
                    st.success("✅ Appointment Booked Successfully!")

        with tab2:
         search = st.text_input("🔍 Search by Patient or Doctor Name")
         query = """
            SELECT a.appointment_id, p.name AS patient, d.name AS doctor,
                   d.specialization, a.appointment_date, a.appointment_time,
                   a.reason, a.status
            FROM appointments a
            JOIN patients p ON a.patient_id = p.patient_id
            JOIN doctors d ON a.doctor_id = d.doctor_id
        """
        if search:
            data = fetch_data(query + " WHERE p.name LIKE %s OR d.name LIKE %s ORDER BY a.appointment_date",
                              (f"%{search}%", f"%{search}%"))
        else:
            data = fetch_data(query + " ORDER BY a.appointment_date DESC")
        
        if data:
            st.dataframe(pd.DataFrame(data), use_container_width=True)
        else:
            st.warning("No appointments found")

        with tab3:
         aid = st.number_input("Enter Appointment ID", min_value=1, step=1)
         new_status = st.selectbox("Status", ["Scheduled", "Completed", "Cancelled"])
        
        col1, col2 = st.columns(2)
        if col1.button("✏️ Update Status"):
            run_query("UPDATE appointments SET status=%s WHERE appointment_id=%s", (new_status, aid))
            st.success("✅ Appointment Updated!")
        if col2.button("🗑️ Cancel / Delete"):
            run_query("DELETE FROM appointments WHERE appointment_id=%s", (aid,))
            st.warning("🗑️ Appointment Deleted!") 
# ----------------------------
#       Prescriptions
# ----------------------------
elif menu == "💊 Prescriptions":
    st.title("💊 Prescriptions")
    tab1, tab2 = st.tabs(["➕ Add Prescription", "👀 View & 🔍 Search"])
    
    patients = fetch_data("SELECT patient_id, name FROM patients")
    doctors = fetch_data("SELECT doctor_id, name FROM doctors")
    patient_dict = {p['name']: p['patient_id'] for p in patients}
    doctor_dict = {d['name']: d['doctor_id'] for d in doctors}

    with tab1:
        with st.form("add_prescription"):
            patient = st.selectbox("Select Patient", list(patient_dict.keys()))
            doctor = st.selectbox("Select Doctor", list(doctor_dict.keys()))
            medicine = st.text_input("Medicine Name")
            dosage = st.text_input("Dosage (Ex: 1-0-1 after food)")
            duration = st.text_input("Duration (Ex: 5 days)")
            if st.form_submit_button("💊 Save Prescription"):
                run_query("INSERT INTO prescriptions (patient_id, doctor_id, medicine, dosage, duration, prescription_date) VALUES (%s,%s,%s,%s,%s,CURDATE())",
                          (patient_dict[patient], doctor_dict[doctor], medicine, dosage, duration))
                st.success("✅ Prescription Saved!")

    with tab2:
        search = st.text_input("🔍 Search Patient Name")
        query = """SELECT pr.prescription_id, p.name AS patient, d.name AS doctor,
                   pr.medicine, pr.dosage, pr.duration, pr.prescription_date
                   FROM prescriptions pr
                   JOIN patients p ON pr.patient_id=p.patient_id
                   JOIN doctors d ON pr.doctor_id=d.doctor_id"""
        data = fetch_data(query + " WHERE p.name LIKE %s", (f"%{search}%",)) if search else fetch_data(query)
        if data:
            st.dataframe(pd.DataFrame(data), use_container_width=True)
# -----------------------------------
#           Laboratory
# -----------------------------------
elif menu == "🧪 Laboratory":
    st.title("🧪 Laboratory Records")
    tab1, tab2, tab3 = st.tabs(["➕ Add Lab Report", "👀 View & 🔍 Search", "🗑️ Delete"])
    
    patients = fetch_data("SELECT patient_id, name FROM patients")
    patient_dict = {p['name']: p['patient_id'] for p in patients}

    with tab1:
        with st.form("add_lab"):
            patient = st.selectbox("Select Patient", list(patient_dict.keys()))
            test = st.selectbox("Test Name", ["Blood Test","Sugar Test","X-Ray","ECG","MRI Scan","Urine Test","COVID Test"])
            result = st.text_input("Result (Ex: Normal, 120 mg/dL)")
            cost = st.number_input("Cost ₹", 0, 20000)
            if st.form_submit_button("🧪 Save Report"):
                run_query("INSERT INTO lab_records (patient_id, test_name, result, test_date, cost) VALUES (%s,%s,%s,CURDATE(),%s)",
                          (patient_dict[patient], test, result, cost))
                st.success("✅ Lab Report Saved!")

    with tab2:
        search = st.text_input("🔍 Search Patient or Test")
        query = """SELECT l.lab_id, p.name AS patient, l.test_name, l.result, l.test_date, l.cost
                   FROM lab_records l JOIN patients p ON l.patient_id=p.patient_id"""
        data = fetch_data(query + " WHERE p.name LIKE %s OR l.test_name LIKE %s", (f"%{search}%", f"%{search}%")) if search else fetch_data(query)
        if data:
            st.dataframe(pd.DataFrame(data), use_container_width=True)
            
  
    with tab3:
        lid = st.number_input("Enter Lab ID to Delete", min_value=1, step=1)
        if st.button("🗑️ Delete Report"):
            run_query("DELETE FROM lab_records WHERE lab_id=%s", (lid,))
            st.warning("Deleted!")
# ------------------------------------------
#       Pharmacy
# ------------------------------------------
elif menu == "💉 Pharmacy":
    st.title("💉 Pharmacy Management")
    
    low = fetch_data("SELECT * FROM pharmacy WHERE stock < 10")
    if low:
        st.error(f"⚠️ Low Stock Alert! {len(low)} medicine(s) below 10")
        st.dataframe(pd.DataFrame(low), use_container_width=True)

    tab1, tab2, tab3 = st.tabs(["➕ Add Medicine", "👀 View & 🔍 Search", "✏️ Update Stock / 🗑️ Delete"])
    
    with tab1:
        with st.form("add_medicine"):
            name = st.text_input("Medicine Name")
            stock = st.number_input("Stock Quantity", 0, 10000)
            price = st.number_input("Price ₹", 0, 5000)
            expiry = st.date_input("Expiry Date")
            if st.form_submit_button("➕ Add Medicine"):
                run_query("INSERT INTO pharmacy (medicine_name, stock, price, expiry_date) VALUES (%s,%s,%s,%s)",
                          (name, stock, price, expiry))
                st.success("✅ Medicine Added!")

    with tab2:
        search = st.text_input("🔍 Search Medicine")
        data = fetch_data("SELECT * FROM pharmacy WHERE medicine_name LIKE %s", (f"%{search}%",)) if search else fetch_data("SELECT * FROM pharmacy")
        if data:
            st.dataframe(pd.DataFrame(data), use_container_width=True)

    with tab3:
        mid = st.number_input("Enter Medicine ID", min_value=1, step=1)
        new_stock = st.number_input("New Stock", 0, 10000)
        col1, col2 = st.columns(2)
        if col1.button("✏️ Update Stock"):
            run_query("UPDATE pharmacy SET stock=%s WHERE medicine_id=%s", (new_stock, mid))
            st.success("✅ Stock Updated!")
        if col2.button("🗑️ Delete Medicine"):
            run_query("DELETE FROM pharmacy WHERE medicine_id=%s", (mid,))
            st.warning("Deleted!")
# --------------------------------
#    Billing & Discharge
# --------------------------------
elif menu == "🧾 Billing & Discharge":
    st.title("🧾 Billing & Discharge")
    tab1, tab2 = st.tabs(["➕ Create Bill", "👀 View Bills"])
    
    patients = fetch_data("SELECT patient_id, name FROM patients")
    patient_dict = {p['name']: p['patient_id'] for p in patients}

    with tab1:
        with st.form("create_bill"):
            patient = st.selectbox("Select Patient", list(patient_dict.keys()))
            total = st.number_input("Total Amount ₹", 0, 500000)
            paid = st.number_input("Paid Amount ₹", 0, 500000)
            status = st.selectbox("Payment Status", ["Paid", "Pending", "Partial"])
            
            if st.form_submit_button("🧾 Generate Bill"):
                pid = patient_dict[patient]
                run_query("INSERT INTO billing (patient_id, total_amount, paid_amount, bill_date, payment_status) VALUES (%s,%s,%s,CURDATE(),%s)",
                          (pid, total, paid, status))
                # Advanced logic: auto discharge if fully paid
                if status == "Paid":
                    run_query("UPDATE patients SET status='Discharged' WHERE patient_id=%s", (pid,))
                    st.success("✅ Bill Paid & Patient Discharged!")
                else:
                    st.success("✅ Bill Created!")

    with tab2:
        data = fetch_data("""SELECT b.bill_id, p.name AS patient, b.total_amount,
                             b.paid_amount, (b.total_amount-b.paid_amount) AS balance,
                             b.bill_date, b.payment_status
                             FROM billing b JOIN patients p ON b.patient_id=p.patient_id
                             ORDER BY b.bill_id DESC""")
        if data:
            df = pd.DataFrame(data)
            st.dataframe(df, use_container_width=True)
            st.download_button("⬇️ Download Bills CSV", df.to_csv(index=False), "bills.csv")
#-----------------------------------
#  Patient Profile & Print Bill
#----------------------------------
elif menu == "🔍 Patient Profile":
    st.title("🔍 Patient Complete Profile")
    st.markdown("Search any patient and see full medical history in one place.")
    st.markdown("---")

    patients = fetch_data("SELECT patient_id, name, phone FROM patients ORDER BY name")

    if not patients:
        st.warning("No patients found")
    else:
        patient_dict = {f"{p['name']} | {p['phone']} | ID:{p['patient_id']}": p['patient_id'] for p in patients}
        selected = st.selectbox("Select / Search Patient", list(patient_dict.keys()))
        pid = patient_dict[selected]

        patient = fetch_data("SELECT * FROM patients WHERE patient_id=%s", (pid,))[0]

        col1, col2, col3, col4 = st.columns(4)
        col1.metric("🧑 Patient", patient['name'])
        col2.metric("🎂 Age / Gender", f"{patient['age']} / {patient['gender']}")
        col3.metric("🩸 Blood Group", patient['blood_group'])
        col4.metric("🏥 Status", patient['status'])

        st.info(f"📞 Phone: {patient['phone']}  |  📍 Address: {patient['address']}  |  📅 Admission: {patient['admission_date']}")

        tab1, tab2, tab3, tab4 = st.tabs(["📅 Appointments", "💊 Prescriptions", "🧪 Lab Reports", "🧾 Bills"])

        with tab1:
            data = fetch_data("SELECT d.name AS Doctor, d.specialization, a.appointment_date, a.appointment_time, a.reason, a.status FROM appointments a JOIN doctors d ON a.doctor_id=d.doctor_id WHERE a.patient_id=%s ORDER BY a.appointment_date DESC", (pid,))
            if data:
                st.dataframe(pd.DataFrame(data), use_container_width=True, hide_index=True)
            else:
                st.info("No appointments")

        with tab2:
            data = fetch_data("SELECT d.name AS Doctor, pr.medicine, pr.dosage, pr.duration, pr.prescription_date FROM prescriptions pr JOIN doctors d ON pr.doctor_id=d.doctor_id WHERE pr.patient_id=%s ORDER BY pr.prescription_date DESC", (pid,))
            if data:
                st.dataframe(pd.DataFrame(data), use_container_width=True, hide_index=True)
            else:
                st.info("No prescriptions")

        with tab3:
            data = fetch_data("SELECT test_name, result, test_date, cost FROM lab_records WHERE patient_id=%s", (pid,))
            if data:
                st.dataframe(pd.DataFrame(data), use_container_width=True, hide_index=True)
            else:
                st.info("No lab reports")

        with tab4:
            bills = fetch_data("SELECT * FROM billing WHERE patient_id=%s ORDER BY bill_id DESC", (pid,))
            if bills:
                st.dataframe(pd.DataFrame(bills), use_container_width=True, hide_index=True)
                bill = bills[0]
                balance = float(bill['total_amount']) - float(bill['paid_amount'])
                bill_text = f"Bill ID: {bill['bill_id']}\nPatient: {patient['name']}\nTotal: Rs.{bill['total_amount']}\nPaid: Rs.{bill['paid_amount']}\nBalance: Rs.{balance}\nStatus: {bill['payment_status']}"
                st.subheader("🖨️ Printable Bill")
                st.code(bill_text)
                st.download_button("⬇️ Download Bill", bill_text, file_name="bill.txt")
            else:
                st.info("No bills generated yet")