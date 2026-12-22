CREATE DATABASE hospital_db;
USE hospital_db;
SHOW TABLES;
	USE hospital_db;
    
-- Create First Table - Patients
-- --------------- patients module -- -------------
CREATE TABLE patients (
    patient_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    age INT,
    gender VARCHAR(10),
    phone VARCHAR(15),
    blood_group VARCHAR(5),
    address TEXT,
    admission_date DATE,
    status VARCHAR(20) DEFAULT 'Admitted'
);
INSERT INTO patients (name, age, gender, phone, blood_group, admission_date)
VALUES ('Rahul Sharma', 25, 'Male', '9876543210', 'O+', CURDATE());

SELECT * FROM patients;

USE hospital_db;

-- ------------------- Doctors Module --------------
CREATE TABLE doctors (
    doctor_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    specialization VARCHAR(100),
    phone VARCHAR(15),
    email VARCHAR(100),
    experience INT,
    consultation_fee DECIMAL(10,2)
);

INSERT INTO doctors (name, specialization, phone, email, experience, consultation_fee)
VALUES ('Dr. Priya Reddy', 'Cardiologist', '9123456780', 'priya@hospital.com', 8, 800);

SELECT * FROM doctors;

-- --------- Appointments ------------
USE hospital_db;

CREATE TABLE appointments (
    appointment_id INT AUTO_INCREMENT PRIMARY KEY,
    patient_id INT,
    doctor_id INT,
    appointment_date DATE,
    appointment_time TIME,
    reason VARCHAR(255),
    status VARCHAR(20) DEFAULT 'Scheduled',
    FOREIGN KEY (patient_id) REFERENCES patients(patient_id) ON DELETE CASCADE,
    FOREIGN KEY (doctor_id) REFERENCES doctors(doctor_id) ON DELETE CASCADE
);
 -- -----------------Prescriptions----------------------------
USE hospital_db;

CREATE TABLE prescriptions (
    prescription_id INT AUTO_INCREMENT PRIMARY KEY,
    patient_id INT,
    doctor_id INT,
    medicine VARCHAR(255),
    dosage VARCHAR(100),
    duration VARCHAR(50),
    prescription_date DATE,
    FOREIGN KEY (patient_id) REFERENCES patients(patient_id) ON DELETE CASCADE,
    FOREIGN KEY (doctor_id) REFERENCES doctors(doctor_id) ON DELETE CASCADE
);
-- ---------------Laboratory--------------------------------
CREATE TABLE lab_records (
    lab_id INT AUTO_INCREMENT PRIMARY KEY,
    patient_id INT,
    test_name VARCHAR(100),
    result VARCHAR(255),
    test_date DATE,
    cost DECIMAL(10,2),
    FOREIGN KEY (patient_id) REFERENCES patients(patient_id) ON DELETE CASCADE
);
-- -------------Pharmacy+Billing---------------------------------
USE hospital_db; 




CREATE TABLE pharmacy (
    medicine_id INT AUTO_INCREMENT PRIMARY KEY,
    medicine_name VARCHAR(100),
    stock INT,
    price DECIMAL(10,2),
    expiry_date DATE
);

CREATE TABLE billing (
    bill_id INT AUTO_INCREMENT PRIMARY KEY,
    patient_id INT,
    total_amount DECIMAL(10,2),
    paid_amount DECIMAL(10,2),
    bill_date DATE,
    payment_status VARCHAR(20),
    FOREIGN KEY (patient_id) REFERENCES patients(patient_id) ON DELETE CASCADE
);

INSERT INTO pharmacy (medicine_name, stock, price, expiry_date) VALUES
('Paracetamol', 100, 20, '2027-12-31'),
('Amoxicillin', 8, 150, '2026-06-30');
show tables;
select*from patients;
select*from doctors;
select*from pharmacy;
select*from appointments;
select*from billing;
select*from lab_records;
select*from prescriptions;

USE hospital_db;

INSERT INTO patients (name, age, gender, phone, blood_group, address, admission_date, status) VALUES
('Ananya Reddy', 28, 'Female', '9876543211', 'B+', 'Hyderabad', CURDATE(), 'Admitted'),
('【entity-Vikram Singh¦canonical_name=Vikram Singh】', 45, 'Male', '9876543212', 'O+', 'Delhi', CURDATE(), 'Admitted'),
('Sneha Patel', 32, 'Female', '9876543213', 'A+', 'Mumbai', CURDATE(), 'Admitted'),
('Arjun Kumar', 19, 'Male', '9876543214', 'AB+', 'Chennai', CURDATE(), 'Discharged'),
('Meera Nair', 60, 'Female', '9876543215', 'O-', 'Kochi', CURDATE(), 'Admitted'),
('【entity-Kiran Rao¦canonical_name=Kiran Rao】', 38, 'Male', '9876543216', 'B-', 'Bangalore', CURDATE(), 'Admitted');

INSERT INTO doctors (name, specialization, phone, email, experience, consultation_fee) VALUES
('Dr. Amit Verma', 'Neurologist', '9123456781', 'amit@hospital.com', 12, 1000),
('Dr. Sara Khan', 'Pediatrician', '9123456782', 'sara@hospital.com', 6, 600),
('Dr. Rohit Mehta', 'Orthopedic', '9123456783', 'rohit@hospital.com', 10, 900),
('Dr. Kavya Iyer', 'Dermatologist', '9123456784', 'kavya@hospital.com', 5, 700),
('Dr. John Mathew', 'General Physician', '9123456785', 'john@hospital.com', 15, 500);

INSERT INTO pharmacy (medicine_name, stock, price, expiry_date) VALUES
('Cetirizine', 200, 30, '2027-08-31'),
('Metformin', 150, 80, '2027-03-31'),
('Vitamin D3', 5, 250, '2026-12-31'),
('Omeprazole', 90, 60, '2027-05-31');
select*from patients;
select*from doctors;
select*from pharmacy;
select*from appointments;
select*from billing;
select*from lab_records;
select*from prescriptions;


USE hospital_db;

-- PATIENTS DATA
INSERT INTO patients (name, age, gender, phone, blood_group, address, admission_date, status) VALUES
('【entity-Rahul Sharma¦canonical_name=Rahul Sharma】', 25, 'Male', '9876543210', 'O+', 'Hyderabad', CURDATE(), 'Admitted'),
('Ananya Reddy', 28, 'Female', '9876543211', 'B+', 'Hyderabad', CURDATE(), 'Admitted'),
('【entity-Vikram Singh¦canonical_name=Vikram Singh】', 45, 'Male', '9876543212', 'O+', 'Delhi', CURDATE(), 'Admitted'),
('Sneha Patel', 32, 'Female', '9876543213', 'A+', 'Mumbai', CURDATE(), 'Admitted'),
('Arjun Kumar', 19, 'Male', '9876543214', 'AB+', 'Chennai', CURDATE(), 'Discharged'),
('Meera Nair', 60, 'Female', '9876543215', 'O-', 'Kochi', CURDATE(), 'Admitted'),
('【entity-Kiran Rao¦canonical_name=Kiran Rao】', 38, 'Male', '9876543216', 'B-', 'Bangalore', CURDATE(), 'Admitted'),
('Divya Sri', 24, 'Female', '9876543217', 'A-', 'Vijayawada', CURDATE(), 'Admitted'),
('Mohammed Ali', 52, 'Male', '9876543218', 'AB-', 'Hyderabad', CURDATE(), 'Admitted'),
('Lakshmi Devi', 67, 'Female', '9876543219', 'O+', 'Warangal', CURDATE(), 'Discharged');

-- DOCTORS DATA
INSERT INTO doctors (name, specialization, phone, email, experience, consultation_fee) VALUES
('Dr. Priya Reddy', 'Cardiologist', '9123456780', 'priya@hospital.com', 8, 800),
('Dr. Amit Verma', 'Neurologist', '9123456781', 'amit@hospital.com', 12, 1000),
('Dr. Sara Khan', 'Pediatrician', '9123456782', 'sara@hospital.com', 6, 600),
('Dr. Rohit Mehta', 'Orthopedic', '9123456783', 'rohit@hospital.com', 10, 900),
('Dr. Kavya Iyer', 'Dermatologist', '9123456784', 'kavya@hospital.com', 5, 700),
('Dr. John Mathew', 'General Physician', '9123456785', 'john@hospital.com', 15, 500),
('Dr. Neha Gupta', 'Gynecologist', '9123456786', 'neha@hospital.com', 9, 850),
('Dr. Sanjay Kumar', 'Cardiologist', '9123456787', 'sanjay@hospital.com', 14, 1200);

-- PHARMACY MEDICINES
INSERT INTO pharmacy (medicine_name, stock, price, expiry_date) VALUES
('Paracetamol 500mg', 500, 20, '2027-12-31'),
('Amoxicillin 250mg', 200, 150, '2027-06-30'),
('Cetirizine 10mg', 300, 30, '2027-08-31'),
('Metformin 500mg', 250, 80, '2027-03-31'),
('Omeprazole 20mg', 180, 60, '2027-05-31'),
('Vitamin D3', 120, 250, '2027-11-30'),
('Azithromycin 500mg', 150, 180, '2027-04-30'),
('Ibuprofen 400mg', 220, 45, '2027-09-30'),
('Aspirin 75mg', 400, 25, '2027-10-31'),
('Insulin Injection', 80, 450, '2026-12-31'),
('ORS Powder', 350, 15, '2027-07-31'),
('Cough Syrup', 90, 110, '2027-02-28'),
('Antiseptic Cream', 140, 95, '2027-06-30'),
('Dolo 650mg', 600, 35, '2027-12-31'),
('Pantoprazole 40mg', 160, 70, '2027-05-31'),
('Losartan 50mg', 130, 120, '2027-08-31'),
('Atorvastatin 10mg', 110, 140, '2027-09-30'),
('Salbutamol Inhaler', 60, 280, '2027-03-31'),
('Bandage Roll', 500, 40, '2028-01-31'),
('Glucose Bottle', 75, 90, '2027-01-31');

-- CHECK DATA
SELECT COUNT(*) AS total_patients FROM patients;
SELECT COUNT(*) AS total_doctors FROM doctors;
SELECT COUNT(*) AS total_medicines FROM pharmacy;

USE hospital_db;


USE hospital_db;

UPDATE pharmacy SET stock = 200 WHERE medicine_id = 2;

UPDATE pharmacy SET stock = 150 WHERE medicine_id = 6;

SELECT * FROM pharmacy WHERE stock < 10;
select * from pharmacy;

USE hospital_db;

INSERT INTO pharmacy (medicine_name, stock, price, expiry_date) VALUES
('Ciprofloxacin 500mg', 140, 160, '2027-06-30'),
('Doxycycline 100mg', 110, 90, '2027-05-31'),
('Prednisolone 10mg', 85, 75, '2027-04-30'),
('Gabapentin 300mg', 95, 210, '2027-08-31'),
('Tramadol 50mg', 70, 130, '2027-03-31'),
('Diclofenac Gel', 160, 85, '2027-11-30'),
('Betadine Solution', 200, 65, '2027-12-31'),
('Hydrogen Peroxide', 180, 50, '2027-10-31'),
('Surgical Gloves (Pair)', 1000, 20, '2028-06-30'),
('Face Mask N95', 800, 35, '2028-03-31'),
('Hand Sanitizer 500ml', 250, 180, '2027-09-30'),
('Calcium Tablets', 300, 150, '2027-07-31'),
('Iron Tablets', 280, 100, '2027-06-30'),
('Multivitamin Tablets', 350, 220, '2027-12-31'),
('Folic Acid 5mg', 220, 40, '2027-05-31'),
('Levothyroxine 50mcg', 130, 95, '2027-04-30'),
('Montelukast 10mg', 145, 175, '2027-08-31'),
('Domperidone 10mg', 190, 55, '2027-03-31'),
('Loperamide 2mg', 120, 45, '2027-02-28'),
('Eye Drops', 90, 85, '2027-01-31'),
('Ear Drops', 75, 70, '2027-01-31'),
('Antifungal Cream', 105, 125, '2027-06-30'),
('Burn Cream', 65, 115, '2027-05-31'),
('Cotton Roll 500g', 400, 90, '2028-01-31'),
('Syringe 5ml', 1500, 10, '2028-12-31');

SELECT COUNT(*) AS total_medicines FROM pharmacy;
USE hospital_db;

-- TODAY APPOINTMENTS
INSERT INTO appointments (patient_id, doctor_id, appointment_date, appointment_time, reason, status)
SELECT p.patient_id, d.doctor_id, CURDATE(), '10:00:00', 'Chest pain checkup', 'Scheduled'
FROM patients p, doctors d
WHERE p.name LIKE '%Rahul%' AND d.name LIKE '%Priya%' LIMIT 1;

INSERT INTO appointments (patient_id, doctor_id, appointment_date, appointment_time, reason, status)
SELECT p.patient_id, d.doctor_id, CURDATE(), '10:30:00', 'Fever and cold', 'Scheduled'
FROM patients p, doctors d
WHERE p.name LIKE '%Ananya%' AND d.name LIKE '%John%' LIMIT 1;

INSERT INTO appointments (patient_id, doctor_id, appointment_date, appointment_time, reason, status)
SELECT p.patient_id, d.doctor_id, CURDATE(), '11:00:00', 'Knee pain', 'Scheduled'
FROM patients p, doctors d
WHERE p.name LIKE '%Vikram%' AND d.name LIKE '%Rohit%' LIMIT 1;

INSERT INTO appointments (patient_id, doctor_id, appointment_date, appointment_time, reason, status)
SELECT p.patient_id, d.doctor_id, CURDATE(), '11:30:00', 'Skin allergy', 'Scheduled'
FROM patients p, doctors d
WHERE p.name LIKE '%Sneha%' AND d.name LIKE '%Kavya%' LIMIT 1;

INSERT INTO appointments (patient_id, doctor_id, appointment_date, appointment_time, reason, status)
SELECT p.patient_id, d.doctor_id, CURDATE(), '12:00:00', 'Child vaccination', 'Scheduled'
FROM patients p, doctors d
WHERE p.name LIKE '%Meera%' AND d.name LIKE '%Sara%' LIMIT 1;

INSERT INTO appointments (patient_id, doctor_id, appointment_date, appointment_time, reason, status)
SELECT p.patient_id, d.doctor_id, CURDATE(), '12:30:00', 'Headache and migraine', 'Scheduled'
FROM patients p, doctors d
WHERE p.name LIKE '%Kiran%' AND d.name LIKE '%Amit%' LIMIT 1;

-- PRESCRIPTIONS
INSERT INTO prescriptions (patient_id, doctor_id, medicine, dosage, duration, prescription_date)
SELECT p.patient_id, d.doctor_id, 'Paracetamol 500mg', '1-0-1 after food', '5 days', CURDATE()
FROM patients p, doctors d WHERE p.name LIKE '%Rahul%' AND d.name LIKE '%Priya%' LIMIT 1;

INSERT INTO prescriptions (patient_id, doctor_id, medicine, dosage, duration, prescription_date)
SELECT p.patient_id, d.doctor_id, 'Cetirizine 10mg', '0-0-1 night', '3 days', CURDATE()
FROM patients p, doctors d WHERE p.name LIKE '%Sneha%' AND d.name LIKE '%Kavya%' LIMIT 1;

INSERT INTO prescriptions (patient_id, doctor_id, medicine, dosage, duration, prescription_date)
SELECT p.patient_id, d.doctor_id, 'Ibuprofen 400mg', '1-1-1 after food', '7 days', CURDATE()
FROM patients p, doctors d WHERE p.name LIKE '%Vikram%' AND d.name LIKE '%Rohit%' LIMIT 1;

-- LAB REPORTS
INSERT INTO lab_records (patient_id, test_name, result, test_date, cost)
SELECT patient_id, 'Blood Test', 'Normal', CURDATE(), 500 FROM patients WHERE name LIKE '%Rahul%' LIMIT 1;

INSERT INTO lab_records (patient_id, test_name, result, test_date, cost)
SELECT patient_id, 'Sugar Test', '120 mg/dL', CURDATE(), 300 FROM patients WHERE name LIKE '%Meera%' LIMIT 1;

INSERT INTO lab_records (patient_id, test_name, result, test_date, cost)
SELECT patient_id, 'ECG', 'Normal', CURDATE(), 800 FROM patients WHERE name LIKE '%Vikram%' LIMIT 1;

INSERT INTO lab_records (patient_id, test_name, result, test_date, cost)
SELECT patient_id, 'X-Ray', 'No fracture', CURDATE(), 600 FROM patients WHERE name LIKE '%Kiran%' LIMIT 1;

SELECT COUNT(*) AS today_appointments FROM appointments WHERE appointment_date = CURDATE();
