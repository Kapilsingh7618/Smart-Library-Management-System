
from db_config import create_connection


# 1. ADD STUDENT
def add_student(name, email, mobile, course):
    connection = create_connection()

    if connection is None:
        print("Database connection failed.")
        return

    cursor = connection.cursor()

    try:
        query = """
        INSERT INTO students
        (student_name, email, mobile, course)
        VALUES (%s, %s, %s, %s)
        """

        values = (name, email, mobile, course)
        cursor.execute(query, values)
        connection.commit()

        print("Student added successfully!")

    except Exception as error:
        connection.rollback()
        print("Add Student Error:", error)

    finally:
        cursor.close()
        connection.close()


# 2. VIEW STUDENTS
def view_students():
    connection = create_connection()

    if connection is None:
        print("Database connection failed.")
        return

    cursor = connection.cursor()

    try:
        cursor.execute("""
            SELECT student_id, student_name, email, mobile, course
            FROM students
            ORDER BY student_id
        """)

        records = cursor.fetchall()

        for student in records:
            print(student)

        return records

    except Exception as error:
        print("View Students Error:", error)

    finally:
        cursor.close()
        connection.close()


# 3. SEARCH STUDENT
def search_student(student_id):
    connection = create_connection()

    if connection is None:
        print("Database connection failed.")
        return

    cursor = connection.cursor()

    try:
        cursor.execute("""
            SELECT student_id, student_name, email, mobile, course
            FROM students
            WHERE student_id = %s
        """, (student_id,))

        student = cursor.fetchone()

        if student:
            print("Student Found:", student)
        else:
            print("Student Not Found!")

        return student

    except Exception as error:
        print("Search Student Error:", error)

    finally:
        cursor.close()
        connection.close()


# 4. UPDATE STUDENT
def update_student(student_id, name, email, mobile, course):
    connection = create_connection()

    if connection is None:
        print("Database connection failed.")
        return

    cursor = connection.cursor()

    try:
        query = """
        UPDATE students
        SET student_name = %s,
            email = %s,
            mobile = %s,
            course = %s
        WHERE student_id = %s
        """

        values = (name, email, mobile, course, student_id)
        cursor.execute(query, values)
        connection.commit()

        if cursor.rowcount > 0:
            print("Student updated successfully!")
        else:
            print("Student not found.")

    except Exception as error:
        connection.rollback()
        print("Update Student Error:", error)

    finally:
        cursor.close()
        connection.close()
