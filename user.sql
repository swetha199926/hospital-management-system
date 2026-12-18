USE hospital_db;
CREATE USER 'hospital_user'@'localhost' IDENTIFIED BY 'hospital123';
GRANT ALL PRIVILEGES ON hospital_db.* TO 'hospital_user'@'localhost';
FLUSH PRIVILEGES;
-- usename : hospital_user
-- password : hospital123