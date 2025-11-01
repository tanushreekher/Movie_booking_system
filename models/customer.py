from db.db_conn import connection
conn = connection()
cursor = conn.cursor()

def register_customer():
    id = input("Enter Customer Id: ")
    name = input("Enter Customer Name: ")
    email = input("Enter Customer email: ")
    phone = input("Enter Mobile number of customer: ")
    cursor.execute("INSERT INTO Customer (Customer_id, Customer_Name, Email, Contact) VALUES (%s, %s, %s, %s)", (id, name, email, phone))
    conn.commit()
    print("Customer registered Successfully!")