
import mysql.connector
from mysql.connector import Error


def create_connection():

    try:

        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="library_management"
        )

        if connection.is_connected():

            print("Database Connected Successfully!")

            return connection

    except Error as e:

        print("Database Connection Failed:", e)

        return None


# Test Database Connection
if __name__ == "__main__":

    connection = create_connection()

    if connection:
        connection.close()
        print("Connection Closed!")
