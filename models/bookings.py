from db.db_conn import connection
from models.ticket_generator import generate_ticket_file, cancel_ticket_file

conn = connection()
cursor = conn.cursor()

def book_ticket():
    m_id = input("Enter movie Id to book: ")
    c_id = input("Enter Customer Id: ")
    seat_type = input("Enter the seat type: (Gold / Silver / Platinum): ").capitalize()
    no_of_seats = int(input("Enter Number of seats to book: "))

    cursor.execute("SELECT * FROM Movies WHERE Movie_id = %s", (m_id,))
    movie = cursor.fetchone()
    if not movie:
        print("Movie Not Found!")
        return

    cursor.execute(f"SELECT {seat_type}_Seats, {seat_type}_Price, Movie_Name FROM Movies WHERE Movie_ID = %s", (m_id,))
    result = cursor.fetchone()
    available_seats, seat_price, movie_name = result

    if no_of_seats > available_seats:
        print(f"Only {available_seats} {seat_type} seats are available")
        return

    total_amount = seat_price * no_of_seats

    cursor.execute(f"""
        UPDATE Movies 
        SET {seat_type}_Seats = {seat_type}_Seats - %s 
        WHERE Movie_ID = %s
    """, (no_of_seats, m_id))
    conn.commit()

    cursor.execute("""
        INSERT INTO Bookings (Customer_ID, Movie_ID, Seats_booked, Booking_date, Payment_done, Total_amount)
        VALUES (%s, %s, %s, NOW(), %s, %s)
    """, (c_id, m_id, no_of_seats, True, total_amount))
    conn.commit()

    booking_id = cursor.lastrowid

    cursor.execute("SELECT Booking_date FROM Bookings WHERE Booking_ID = %s", (booking_id,))
    booking_date = cursor.fetchone()[0]

    cursor.execute("SELECT Customer_Name FROM Customer WHERE Customer_ID = %s", (c_id,))
    customer_name = cursor.fetchone()[0].replace(" ", "_")

    print(f"\nBooking Confirmed for '{movie_name}'!")
    print(f"Seat Type: {seat_type}")
    print(f"Seats Booked: {no_of_seats}")
    print(f"Total Amount: ₹{total_amount}")
    print(f"Booking ID: {booking_id}")

    generate_ticket_file(
        booking_id=booking_id,
        customer_name=customer_name,
        movie_name=movie_name,
        seat_type=seat_type,
        seats_booked=no_of_seats,
        total_amount=total_amount,
        booking_date=booking_date
    )

def cancel_booking():
    booking_id = input("Enter Booking ID to cancel: ")

    cursor.execute("""
        SELECT b.Movie_ID, b.Seats_booked, c.Customer_Name
        FROM Bookings b
        JOIN Customer c ON b.Customer_ID = c.Customer_ID
        WHERE b.Booking_ID = %s
    """, (booking_id,))
    booking = cursor.fetchone()

    if not booking:
        print("Booking not found!")
        return

    movie_id, seats_booked, customer_name = booking
    customer_name = customer_name.replace(" ", "_")

    seat_type = input("Enter seat type to restore (Gold / Silver / Platinum): ").capitalize()

    cursor.execute(f"""
        UPDATE Movies 
        SET {seat_type}_Seats = {seat_type}_Seats + %s 
        WHERE Movie_ID = %s
    """, (seats_booked, movie_id))
    conn.commit()

    cursor.execute("DELETE FROM Bookings WHERE Booking_ID = %s", (booking_id,))
    conn.commit()

    cancel_ticket_file(customer_name, booking_id)
    print(f"Booking ID {booking_id} cancelled successfully and {seats_booked} seats restored!")

def view_bookings():
    print("\nView Bookings Options:")
    print("1. View all bookings")
    print("2. View bookings by customer")
    choice = input("Enter choice (1/2): ")

    if choice == '1':
        cursor.execute("""
            SELECT b.Booking_id, c.Customer_Name, m.Movie_Name, b.Seats_booked, b.Total_amount, b.Booking_date
            FROM Bookings b
            JOIN Customer c ON b.Customer_ID = c.Customer_ID
            JOIN Movies m ON b.Movie_ID = m.Movie_ID
        """)
        records = cursor.fetchall()

        if not records:
            print("No bookings found.")
            return

        print("\nAll Bookings:")
        for r in records:
            print(f"Booking ID: {r[0]} | Customer: {r[1]} | Movie: {r[2]} | Seats: {r[3]} | Total: ₹{r[4]} | Date: {r[5]}")

    elif choice == '2':
        c_id = input("Enter Customer ID: ")
        cursor.execute("""
            SELECT b.Booking_id, m.Movie_Name, b.Seats_booked, b.Total_amount, b.Booking_date
            FROM Bookings b
            JOIN Movies m ON b.Movie_ID = m.Movie_ID
            WHERE b.Customer_ID = %s
        """, (c_id,))
        records = cursor.fetchall()

        if not records:
            print("No bookings found for this customer.")
            return

        print(f"\nBookings for Customer ID {c_id}:")
        for r in records:
            print(f"Booking ID: {r[0]} | Movie: {r[1]} | Seats: {r[2]} | Total: ₹{r[3]} | Date: {r[4]}")

    else:
        print("Invalid choice. Please enter 1 or 2.")
