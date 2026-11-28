
from db_config import create_connection
from mysql.connector import Error


def library_statistics():

    connection = create_connection()

    if connection is None:
        return

    cursor = connection.cursor()

    try:

        # Total Books
        cursor.execute(
            "SELECT SUM(total_quantity) FROM books"
        )

        total_books = cursor.fetchone()[0] or 0

        # Available Books
        cursor.execute(
            "SELECT SUM(available_quantity) FROM books"
        )

        available_books = cursor.fetchone()[0] or 0

        # Total Students
        cursor.execute(
            "SELECT COUNT(*) FROM students"
        )

        total_students = cursor.fetchone()[0]

        # Issued Books
        cursor.execute(
            """
            SELECT COUNT(*)
            FROM book_issues
            WHERE status = 'Issued'
            """
        )

        issued_books = cursor.fetchone()[0]

        # Returned Books
        cursor.execute(
            """
            SELECT COUNT(*)
            FROM book_issues
            WHERE status = 'Returned'
            """
        )

        returned_books = cursor.fetchone()[0]

        # Display Dashboard
        print("\n========== LIBRARY DASHBOARD ==========")

        print("Total Books:", total_books)

        print("Available Books:", available_books)

        print("Total Students:", total_students)

        print("Currently Issued Books:", issued_books)

        print("Returned Books:", returned_books)

        print("=======================================")

    except Error as e:

        print("Error:", e)

    finally:

        cursor.close()
        connection.close()
