import os

def generate_ticket_file(booking_id, customer_name, movie_name, seat_type, seats_booked, total_amount, booking_date):
    if not os.path.exists("tickets"):
        os.makedirs("tickets")

    file_name = f"tickets/{customer_name}_{booking_id}.txt"
    with open(file_name, "w") as file:
        file.write("Movie Ticket Receipt\n")
        file.write("----------------------------\n")
        file.write(f"Booking ID: {booking_id}\n")
        file.write(f"Customer Name: {customer_name}\n")
        file.write(f"Movie Name: {movie_name}\n")
        file.write(f"Seat Type: {seat_type}\n")
        file.write(f"Seats Booked: {seats_booked}\n")
        file.write(f"Total Amount: ₹{total_amount}\n")
        file.write(f"Booking Date: {booking_date}\n")
        file.write("----------------------------\n")
        file.write("Thank you for booking with MovieMania!\n")
    print(f"Ticket generated: {file_name}")

def cancel_ticket_file(customer_name, booking_id):
    file_name = f"tickets/{customer_name}_{booking_id}.txt"
    if os.path.exists(file_name):
        os.remove(file_name)
        print(f"Ticket file '{file_name}' deleted successfully.")
    else:
        print("No ticket file found for this booking.")
