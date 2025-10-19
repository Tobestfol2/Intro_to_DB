import mysql.connector
from mysql.connector import Error

def create_database():
    try:
        # Establish connection to MySQL server
        connection = mysql.connector.connect(
            host="localhost",  # Replace with your host, e.g., '127.0.0.1'
            user="your_username",  # Replace with your MySQL username
            password="your_password"  # Replace with your MySQL password
        )
        
        # Create a cursor to execute queries
        cursor = connection.cursor()
        
        # Create the database if it doesn't exist
        cursor.execute("CREATE DATABASE IF NOT EXISTS alx_book_store")
        
        # Commit the transaction
        connection.commit()
        
        # Print success message
        print("Database 'alx_book_store' created successfully!")
        
    except Error as e:
        # Handle connection or execution errors
        print(f"Error connecting to MySQL or creating database: {e}")
        
    finally:
        # Close cursor and connection if they exist
        if 'cursor' in locals():
            cursor.close()
        if 'connection' in locals() and connection.is_connected():
            connection.close()
            print("MySQL connection closed.")

# Run the function
if __name__ == "__main__":
    create_database()