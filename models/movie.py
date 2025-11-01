from db.db_conn import connection
conn = connection()
cursor = conn.cursor()

def show_movies():
    cursor.execute("SELECT * FROM Movies")
    rows = cursor.fetchall()
    print("\n-------------------- MOVIE LIST --------------------")
    for row in rows:
        print(row)
    
def add_movie():
    id = input("Enter the movie Id: ")
    name = input("Enter Movie Name: ")
    genre = input("Enter the genre of the movie: ")
    time = input("Enter the show time of the movie: ")
    g_seats = input("Enter the total number of Gold seats available: ")
    s_seats = input("Enter the total number of Silver seats available: ")
    p_seats = input("Enter the total number of Platinum seats available: ")
    g_price = input("Enter the price of Gold Seat: ")
    s_price = input("Enter the price of Silver Seat: ")
    p_price = input("Enter the price of Platinum Seat: ")
    cursor.execute("INSERT INTO Movies (Movie_id, Movie_Name, Genre, Show_Time, Gold_Seats, Silver_Seats, Platinum_Seats, Gold_price, Silver_price, Platinum_price) " \
    "VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)", (id, name, genre,time, g_seats,s_seats, p_seats, g_price, s_price, p_price))
    conn.commit()
    print("Movie Added Successfully!!")

def update_seats(movie_id, seat_type, no_of_seats):
    try:
        cursor.execute(f"SELECT {seat_type}_Seats FROM Movies WHERE Movie_ID = %s", (movie_id,))
        result = cursor.fetchone()

        if not result:
            print("Movie not found.")
            return False

        available = result[0]

        if available < no_of_seats:
            print(f"Sorry, only {available} {seat_type} seats are available.")
            return False

        cursor.execute(f"""
            UPDATE Movies
            SET {seat_type}_Seats = {seat_type}_Seats - %s
            WHERE Movie_ID = %s
        """, (no_of_seats, movie_id))
        conn.commit()

        print(f"{no_of_seats} {seat_type} seats successfully booked!")
        return True

    except Exception as e:
        print("Error updating seats:", e)
        return False
