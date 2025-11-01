from db.db_conn import connection
conn = connection()
cursor = conn.cursor()

def create_table_movies():
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Movies(
        Movie_id INT PRIMARY KEY,
        Movie_Name VARCHAR(100),
        Genre VARCHAR(100),
        Show_Time VARCHAR(100),
        Gold_Seats INT,
        Silver_Seats INT,
        Platinum_Seats INT,
        Gold_price DECIMAL(10,2),
        Silver_price DECIMAL(10,2),
        Platinum_price DECIMAL(10,2)
        )
    """)
    conn.commit()

def create_table_customer():
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Customer(
        Customer_id INT PRIMARY KEY,
        Customer_Name VARCHAR(100),
        Email VARCHAR(100),
        Contact VARCHAR(10)
        )
    """)
    conn.commit()

def create_table_bookings():
    cursor.execute("""
      CREATE TABLE IF NOT EXISTS Bookings(
        Booking_id INT PRIMARY KEY,
        Customer_id INT,
        Movie_id INT,
        Seats_booked INT,
        Booking_date DATETIME,
        Payment_done BOOLEAN,
        Total_amount DECIMAL(10,2),
        Ticket_file_path VARCHAR(255)    
        )
   """)
    conn.commit()