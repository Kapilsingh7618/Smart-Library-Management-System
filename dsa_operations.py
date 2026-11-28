
from db_config import create_connection
from mysql.connector import Error


# 1. LINEAR SEARCH
def linear_search(book_names, search_name):

    for book in book_names:

        if book.lower() == search_name.lower():

            print("Book Found!")
            return True

    print("Book Not Found!")
    return False


# 2. BUBBLE SORT
def bubble_sort(student_names):

    names = student_names.copy()

    n = len(names)

    for i in range(n):

        for j in range(0, n - i - 1):

            if names[j].lower() > names[j + 1].lower():

                names[j], names[j + 1] = (
                    names[j + 1],
                    names[j]
                )

    print("Sorted Student Names:", names)

    return names


# 3. CATEGORY-WISE BOOK COUNT
def category_book_count():

    connection = create_connection()

    if connection is None:
        return

    cursor = connection.cursor()

    try:

        query = """
        SELECT category, COUNT(*)
        FROM books
        GROUP BY category
        """

        cursor.execute(query)

        records = cursor.fetchall()

        category_count = {}

        for category, count in records:

            category_count[category] = count

        print("\nCategory-wise Book Count:")
        print(category_count)

        return category_count

    except Error as e:

        print("Error:", e)

    finally:

        cursor.close()
        connection.close()


# 4. GET BOOK NAMES
def get_book_names():

    connection = create_connection()

    if connection is None:
        return []

    cursor = connection.cursor()

    try:

        cursor.execute("SELECT book_name FROM books")

        records = cursor.fetchall()

        book_names = []

        for record in records:
            book_names.append(record[0])

        return book_names

    except Error as e:

        print("Error:", e)
        return []

    finally:

        cursor.close()
        connection.close()


# 5. GET STUDENT NAMES
def get_student_names():

    connection = create_connection()

    if connection is None:
        return []

    cursor = connection.cursor()

    try:

        cursor.execute("SELECT student_name FROM students")

        records = cursor.fetchall()

        student_names = []

        for record in records:
            student_names.append(record[0])

        return student_names

    except Error as e:

        print("Error:", e)
        return []

    finally:

        cursor.close()
        connection.close()
