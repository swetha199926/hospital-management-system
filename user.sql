USE hospital_db;
CREATE USER 'hospital_user'@'localhost' IDENTIFIED BY 'hospital123';
GRANT ALL PRIVILEGES ON hospital_db.* TO 'hospital_user'@'localhost';
FLUSH PRIVILEGES;
-- usename : hospital_user
-- password : hospital123

USE hospital_db;

CREATE TABLE users (
    user_id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) UNIQUE,
    password VARCHAR(100),
    full_name VARCHAR(100),
    role VARCHAR(50),
    department VARCHAR(100)
);

INSERT INTO users (username, password, full_name, role, department) VALUES
('admin', 'admin123', 'System Admin', 'Admin', 'Administration'),
('reception', 'reception123', 'Priya Sharma', 'Receptionist', 'Reception'),
('doctor', 'doctor123', 'Dr. Priya Reddy', 'Doctor', 'Medical'),
('lab', 'lab123', 'Ramesh Kumar', 'Lab Technician', 'Laboratory'),
('pharmacy', 'pharmacy123', 'Anita Verma', 'Pharmacist', 'Pharmacy'),
('billing', 'billing123', 'Suresh Patel', 'Billing Staff', 'Billing');

SELECT * FROM users;