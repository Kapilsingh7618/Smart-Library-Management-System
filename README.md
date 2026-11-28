Smart Library Management System

A Python-based Smart Library Management System developed using Tkinter and MySQL. The application provides a graphical interface to manage books, students, book issues, returns, and library statistics.

Features

1. Book Management

Add new books

View all book records

Search books

Update book details

Delete book records

2. Student Management

Register new students

View student records

Search students

Update student information

Delete student records

3. Book Issue & Return

Issue books to registered students

Automatically calculate a 7-day due date

Update available book quantity

Record actual return dates

Prevent duplicate returns

4. DSA Operations

Linear Search

Bubble Sort

Category-wise book count

5. Library Statistics

Total students

Currently issued books

Returned books

Library statistics

Technologies Used

Programming Language: Python

GUI: Tkinter

Database: MySQL

Database Connector: mysql-connector-python

IDE: PyCharm

Version Control: Git and GitHub

Project Structure

Smart-Library-Management-System/
│
├── MAIN_SMART_LIBRARY_SYSTEM.py
├── books.py
├── students.py
├── issue_return.py
├── db_config.py
├── dsa_operations.py
├── statistics.py
├── library_management.sql
├── requirment.txt
├── README.md
├── .gitignore
│
├── test_books.py
├── test_students.py
├── test_issue_return.py
├── test_dsa.py
└── test_statistics.py

Installation & Setup

1. Clone the repository

git clone https://github.com/Kapilsingh7618/Smart-Library-Management-System.git

2. Open the project folder

cd Smart-Library-Management-System

3. Install dependencies

pip install -r requirment.txt

4. Set up the MySQL database

Start MySQL using XAMPP.

Open phpMyAdmin.

Import the library_management.sql file.

Verify that the library_management database and its tables are created.

5. Configure database connection

Update the MySQL host, username, password, and database name in db_config.py according to your local MySQL configuration.

6. Run the application

python MAIN_SMART_LIBRARY_SYSTEM.py

Future Improvements

Add user authentication and role-based access.

Generate library reports.

Improve dashboard visualizations.

Add overdue book notifications.

Improve application security.

Author

Kapilsingh7618

GitHub: https://github.com/Kapilsingh7618

Developed as a Python Full Stack Development project.