import mysql.connector
from getpass import getpass

print("===================================")
print(" STAYSIGNAL - MYSQL CONNECTION")
print("===================================")

try:
    password = getpass("Enter your MySQL password: ")

    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password=password,
        database="staysignal_db"
    )

    if connection.is_connected():
        print("\nMySQL Database Connected Successfully!")

        cursor = connection.cursor()

        # Display all customer records
        cursor.execute("SELECT * FROM customers")

        records = cursor.fetchall()

        print("\nCUSTOMER RECORDS")
        print("-----------------------------------")

        for record in records:
            print(record)

        print("-----------------------------------")
        print("Total Customers:", len(records))

        # Display churn count
        cursor.execute(
            "SELECT COUNT(*) FROM customers WHERE Churn = 'Yes'"
        )

        churned = cursor.fetchone()[0]

        print("Churned Customers:", churned)

        print("\nStaySignal Database Connection Successful!")

        cursor.close()
        connection.close()

        print("Database Connection Closed.")

except mysql.connector.Error as error:
    print("\nMySQL Connection Error:", error)

except Exception as error:
    print("\nError:", error)