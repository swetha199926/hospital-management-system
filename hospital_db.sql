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

-- ---------Doctors Module------------
