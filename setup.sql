-- Connect to MySQL as root user
mysql -u root -p

-- Drop and recreate database
DROP DATABASE IF EXISTS expense_db;

-- Create database and use it
CREATE DATABASE expense_db;
USE expense_db

--Create table expenses
CREATE TABLE IF NOT EXISTS expenses (
    id INT AUTO_INCREMENT PRIMARY KEY,
    category VARCHAR(100) NOT NULL,
    amount DECIMAL(12,2) NOT NULL,
    expense_date DATE NOT NULL,
    note VARCHAR(255)
);