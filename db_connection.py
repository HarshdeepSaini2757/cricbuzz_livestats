import mysql.connector

def get_connection():
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="root1234",
            database="cricbuzz_db"
        )
        return connection
    except mysql.connector.Error as e:
        print(f"Database connection error: {e}")
        return None
    
# Test connection
if __name__ == "__main__":
    conn = get_connection()
    if conn:
        print("✅ Database connected successfully!")
        conn.close()
    else:
        print("❌ Connection failed!")