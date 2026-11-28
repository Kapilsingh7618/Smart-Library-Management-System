
-- Create Database
CREATE DATABASE IF NOT EXISTS library_management;

-- Select Database
USE library_management;


-- 1. Books Table
CREATE TABLE IF NOT EXISTS books (

    book_id INT PRIMARY KEY AUTO_INCREMENT,

    book_name VARCHAR(100) NOT NULL,

    author VARCHAR(100),

    category VARCHAR(50),

    total_quantity INT NOT NULL,

    available_quantity INT NOT NULL

);


-- 2. Students Table
CREATE TABLE IF NOT EXISTS students (

    student_id INT PRIMARY KEY AUTO_INCREMENT,

    student_name VARCHAR(100) NOT NULL,

    email VARCHAR(100),

    mobile VARCHAR(15),

    course VARCHAR(50)

);


-- 3. Book Issues Table
CREATE TABLE IF NOT EXISTS book_issues (

    issue_id INT PRIMARY KEY AUTO_INCREMENT,

    student_id INT,

    book_id INT,

    issue_date DATE,

    return_date DATE,

    actual_return_date DATE,

    status VARCHAR(20),

    FOREIGN KEY (student_id)
    REFERENCES students(student_id),

    FOREIGN KEY (book_id)
    REFERENCES books(book_id)

);


-- Check Tables
SHOW TABLES;
