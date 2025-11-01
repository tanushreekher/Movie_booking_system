from db.db_conn import connection
from models.customer import *
from models.bookings import *
from models.movie import *
from models.ticket_generator import *
import datetime
from db.tables import create_table_movies, create_table_customer, create_table_bookings
conn = connection()
cursor = conn.cursor()


create_table_movies()
create_table_customer()
create_table_bookings()

# MAIN MENU 
def menu():
    while True:
        print("\n========= MOVIE TICKET BOOKING SYSTEM =========")
        print("1. Add Movie")
        print("2. Show Movies")
        print("3. Register Customer")
        print("4. Book Ticket")
        print("5. Cancel Booking")
        print("6. View Bookings")
        print("7. Exit")

        choice = input("Enter your choice (1-8): ")

        if choice == "1":
            add_movie()
        elif choice == "2":
            show_movies()
        elif choice == "3":
            register_customer()
        elif choice == "4":
            book_ticket()
        elif choice == "5":
            cancel_booking()         
        elif choice == "6":
            view_bookings() 
        elif choice == "7":
            print("Thank you for using MovieMania!")
            break
        else:
            print("Invalid choice. Please try again.")

menu()



