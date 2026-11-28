
from db_config import create_connection
from mysql.connector import Error
from datetime import date, timedelta


# 1. ISSUE BOOK
def issue_book(student_id, book_id):

    connection = create_connection()

    if connection is None:
        return

    cursor = connection.cursor()

    try:

        connection.start_transaction()

        # Check Student
        cursor.execute(
            "SELECT student_id FROM students WHERE student_id = %s",
            (student_id,)
        )

        student = cursor.fetchone()

        if student is None:
            print("Student Not Found!")
            connection.rollback()
            return

        # Check Book Availability
        cursor.execute(
            """
            SELECT available_quantity
            FROM books
            WHERE book_id = %s
            FOR UPDATE
            """,
            (book_id,)
        )

        book = cursor.fetchone()

        if book is None:
            print("Book Not Found!")
            connection.rollback()
            return

        available_quantity = book[0]

        if available_quantity <= 0:
            print("Book Not Available!")
            connection.rollback()
            return

        # Calculate Dates
        issue_date = date.today()

        return_date = issue_date + timedelta(days=7)

        # Insert Issue Record
        query = """
        INSERT INTO book_issues
        (student_id, book_id, issue_date, return_date, status)
        VALUES (%s, %s, %s, %s, %s)
        """

        values = (
            student_id,
            book_id,
            issue_date,
            return_date,
            "Issued"
        )

        cursor.execute(query, values)

        # Decrease Available Quantity
        cursor.execute(
            """
            UPDATE books
            SET available_quantity = available_quantity - 1
            WHERE book_id = %s
            """,
            (book_id,)
        )

        connection.commit()

        print("Book Issued Successfully!")
        print("Issue Date:", issue_date)
        print("Return Date:", return_date)

    except Error as e:

        connection.rollback()
        print("Error:", e)

    finally:

        cursor.close()
        connection.close()


# 2. RETURN BOOK
def return_book(issue_id):

    connection = create_connection()

    if connection is None:
        return

    cursor = connection.cursor()

    try:

        connection.start_transaction()

        # Find Issue Record
        cursor.execute(
            """
            SELECT book_id, status
            FROM book_issues
            WHERE issue_id = %s
            FOR UPDATE
            """,
            (issue_id,)
        )

        issue = cursor.fetchone()

        if issue is None:
            print("Issue Record Not Found!")
            connection.rollback()
            return

        book_id = issue[0]
        status = issue[1]

        # Check Return Status
        if status == "Returned":
            print("Book Already Returned!")
            connection.rollback()
            return

        # Update Issue Record
        actual_return_date = date.today()

        cursor.execute(
            """
            UPDATE book_issues
            SET status = %s,
                actual_return_date = %s
            WHERE issue_id = %s
            """,
            ("Returned", actual_return_date, issue_id)
        )

        # Increase Available Quantity
        cursor.execute(
            """
            UPDATE books
            SET available_quantity = available_quantity + 1
            WHERE book_id = %s
              AND available_quantity < total_quantity
            """,
            (book_id,)
        )

        if cursor.rowcount == 0:
            raise ValueError("Book quantity could not be updated!")

        connection.commit()

        print("Book Returned Successfully!")
        print("Actual Return Date:", actual_return_date)

    except (Error, ValueError) as e:

        connection.rollback()
        print("Error:", e)

    finally:

        cursor.close()
        connection.close()


# 3. VIEW ISSUED BOOKS
def view_issued_books():

    connection = create_connection()

    if connection is None:
        return

    cursor = connection.cursor()

    try:

        query = """
        SELECT
            issue_id,
            student_id,
            book_id,
            issue_date,
            return_date,
            actual_return_date,
            status
        FROM book_issues
        """

        cursor.execute(query)

        records = cursor.fetchall()

        if not records:
            print("No Issue Records Found!")
            return

        print("\n------ BOOK ISSUE RECORDS ------")

        for record in records:

            print(
                "Issue ID:", record[0],
                "| Student ID:", record[1],
                "| Book ID:", record[2],
                "| Issue Date:", record[3],
                "| Return Date:", record[4],
                "| Actual Return:", record[5],
                "| Status:", record[6]
            )

    except Error as e:

        print("Error:", e)

    finally:

        cursor.close()
        connection.close()
