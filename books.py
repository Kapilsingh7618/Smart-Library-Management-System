
from db_config import create_connection
from mysql.connector import Error


# 1. ADD BOOK
def add_book(book_name, author, category, total_quantity):

    if not book_name.strip():
        print("Book name cannot be empty!")
        return

    if total_quantity <= 0:
        print("Quantity must be greater than zero!")
        return

    connection = create_connection()

    if connection is None:
        return

    cursor = connection.cursor()

    try:

        query = """
        INSERT INTO books
        (book_name, author, category, total_quantity, available_quantity)
        VALUES (%s, %s, %s, %s, %s)
        """

        values = (
            book_name,
            author,
            category,
            total_quantity,
            total_quantity
        )

        cursor.execute(query, values)

        connection.commit()

        print("Book Added Successfully!")

    except Error as e:

        connection.rollback()
        print("Error:", e)

    finally:

        cursor.close()
        connection.close()


# 2. VIEW ALL BOOKS
def view_books():

    connection = create_connection()

    if connection is None:
        return

    cursor = connection.cursor()

    try:

        query = "SELECT * FROM books"

        cursor.execute(query)

        records = cursor.fetchall()

        if not records:
            print("No Books Found!")
            return

        print("\n------ BOOK RECORDS ------")

        for book in records:

            print(
                "ID:", book[0],
                "| Name:", book[1],
                "| Author:", book[2],
                "| Category:", book[3],
                "| Total:", book[4],
                "| Available:", book[5]
            )

    except Error as e:

        print("Error:", e)

    finally:

        cursor.close()
        connection.close()


# 3. SEARCH BOOK
def search_book(book_id):

    connection = create_connection()

    if connection is None:
        return

    cursor = connection.cursor()

    try:

        query = "SELECT * FROM books WHERE book_id = %s"

        cursor.execute(query, (book_id,))

        book = cursor.fetchone()

        if book:
            print("\nBook Found!")
            print(book)

        else:
            print("Book Not Found!")

    except Error as e:

        print("Error:", e)

    finally:

        cursor.close()
        connection.close()


# 4. UPDATE BOOK
def update_book(book_id, book_name, author, category, total_quantity):

    if not book_name.strip() or total_quantity < 0:
        print("Invalid book details!")
        return

    connection = create_connection()

    if connection is None:
        return

    cursor = connection.cursor()

    try:

        query = """
        SELECT total_quantity, available_quantity
        FROM books
        WHERE book_id = %s
        """

        cursor.execute(query, (book_id,))

        book = cursor.fetchone()

        if book is None:
            print("Book Not Found!")
            return

        old_total = book[0]
        old_available = book[1]

        issued_quantity = old_total - old_available

        if total_quantity < issued_quantity:
            print("Total quantity cannot be less than issued books!")
            return

        new_available = total_quantity - issued_quantity

        query = """
        UPDATE books
        SET book_name = %s,
            author = %s,
            category = %s,
            total_quantity = %s,
            available_quantity = %s
        WHERE book_id = %s
        """

        values = (
            book_name,
            author,
            category,
            total_quantity,
            new_available,
            book_id
        )

        cursor.execute(query, values)

        connection.commit()

        if cursor.rowcount > 0:
            print("Book Updated Successfully!")
        else:
            print("No Changes Made!")

    except Error as e:

        connection.rollback()
        print("Error:", e)

    finally:

        cursor.close()
        connection.close()



# 5. DELETE BOOK

def delete_book(book_id):

    connection = create_connection()

    if connection is None:
        return

    cursor = connection.cursor()

    try:

        # Check whether this book has any issue history
        query = """
        SELECT COUNT(*)
        FROM book_issues
        WHERE book_id = %s
        """

        cursor.execute(query, (book_id,))

        result = cursor.fetchone()

        issue_count = result[0]

        # Do not delete books having issue history
        if issue_count > 0:

            print(
                "Cannot Delete Book!"
                " This book has issue history."
            )

            return

        # Delete book if no issue history exists
        delete_query = """
        DELETE FROM books
        WHERE book_id = %s
        """

        cursor.execute(delete_query, (book_id,))

        if cursor.rowcount > 0:

            connection.commit()

            print("Book Deleted Successfully!")

        else:

            print("Book Not Found!")

    except Exception as e:

        connection.rollback()

        print("Error Deleting Book:", e)

    finally:

        cursor.close()
        connection.close()

