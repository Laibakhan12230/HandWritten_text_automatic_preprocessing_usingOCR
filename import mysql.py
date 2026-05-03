import mysql.connector

# ------------------------------------------------------------
# Function: Create database and tables (if not exist)
# ------------------------------------------------------------
def setup_database():
    try:
        # Connect to MySQL Server
        mydb = mysql.connector.connect(
            host="localhost",
            user="root",
            password="toor"
        )
        mycursor = mydb.cursor()

        # Create database if it doesn't exist
        mycursor.execute("CREATE DATABASE IF NOT EXISTS vehicle_rental")
        mycursor.execute("USE vehicle_rental")

        # Create table if it doesn't exist
        mycursor.execute("""
            CREATE TABLE IF NOT EXISTS vehicles (
                vehicle_id INT AUTO_INCREMENT PRIMARY KEY,
                vehicle_name VARCHAR(50),
                vehicle_type VARCHAR(30),
                rent_per_day FLOAT,
                availability VARCHAR(10)
            )
        """)

        mydb.commit()
        print("Database and table setup completed successfully.")
        mydb.close()

    except mysql.connector.Error as err:
        print("Error while setting up database:", err)


# ------------------------------------------------------------
# Function: Add new vehicle record
# ------------------------------------------------------------
def add_vehicle():
    try:
        mydb = mysql.connector.connect(host="localhost", user="root", password="toor", database="vehicle_rental")
        mycursor = mydb.cursor()

        name = input("Enter Vehicle Name: ")
        vtype = input("Enter Vehicle Type (Car/Bike/etc.): ")
        rent = float(input("Enter Rent per Day: "))
        availability = input("Enter Availability (Yes/No): ")

        query = "INSERT INTO vehicles(vehicle_name, vehicle_type, rent_per_day, availability) VALUES (%s, %s, %s, %s)"
        data = (name, vtype, rent, availability)
        mycursor.execute(query, data)

        mydb.commit()
        print("Vehicle added successfully.")
        mydb.close()

    except ValueError:
        print("Invalid input. Please enter correct data types.")
    except mysql.connector.Error as err:
        print("Database error:", err)
    except Exception as e:
        print("Unexpected error:", e)


# ------------------------------------------------------------
# Function: View all vehicles
# ------------------------------------------------------------
def view_vehicles():
    try:
        mydb = mysql.connector.connect(host="localhost", user="root", password="toor", database="vehicle_rental")
        mycursor = mydb.cursor()
        mycursor.execute("SELECT * FROM vehicles")
        records = mycursor.fetchall()

        if len(records) == 0:
            print("No vehicle records found.")
        else:
            print("\n{:<10} {:<20} {:<15} {:<15} {:<15}".format("ID", "Name", "Type", "Rent/Day", "Availability"))
            print("-" * 75)
            for row in records:
                print("{:<10} {:<20} {:<15} {:<15} {:<15}".format(row[0], row[1], row[2], row[3], row[4]))

        mydb.close()

    except mysql.connector.Error as err:
        print("Database error:", err)


# ------------------------------------------------------------
# Function: Search vehicle by ID
# ------------------------------------------------------------
def search_vehicle():
    try:
        vid = int(input("Enter Vehicle ID to search: "))
        mydb = mysql.connector.connect(host="localhost", user="root", password="toor", database="vehicle_rental")
        mycursor = mydb.cursor()
        query = "SELECT * FROM vehicles WHERE vehicle_id = %s"
        mycursor.execute(query, (vid,))
        record = mycursor.fetchone()

        if record:
            print("\nVehicle Found:")
            print("ID:", record[0])
            print("Name:", record[1])
            print("Type:", record[2])
            print("Rent per Day:", record[3])
            print("Availability:", record[4])
        else:
            print("No vehicle found with that ID.")

        mydb.close()

    except ValueError:
        print("Please enter a valid numeric Vehicle ID.")
    except mysql.connector.Error as err:
        print("Database error:", err)


# ------------------------------------------------------------
# Function: Update vehicle details
# ------------------------------------------------------------
def update_vehicle():
    try:
        vid = int(input("Enter Vehicle ID to update: "))
        mydb = mysql.connector.connect(host="localhost", user="root", password="toor", database="vehicle_rental")
        mycursor = mydb.cursor()

        print("Select the field to update:")
        print("1. Vehicle Name")
        print("2. Vehicle Type")
        print("3. Rent per Day")
        print("4. Availability")

        choice = int(input("Enter your choice (1-4): "))

        if choice == 1:
            new_value = input("Enter new Vehicle Name: ")
            field = "vehicle_name"
        elif choice == 2:
            new_value = input("Enter new Vehicle Type: ")
            field = "vehicle_type"
        elif choice == 3:
            new_value = float(input("Enter new Rent per Day: "))
            field = "rent_per_day"
        elif choice == 4:
            new_value = input("Enter new Availability (Yes/No): ")
            field = "availability"
        else:
            print("Invalid choice.")
            return

        query = f"UPDATE vehicles SET {field} = %s WHERE vehicle_id = %s"
        mycursor.execute(query, (new_value, vid))
        mydb.commit()

        if mycursor.rowcount > 0:
            print("Vehicle details updated successfully.")
        else:
            print("No record found with that Vehicle ID.")

        mydb.close()

    except ValueError:
        print("Invalid input type.")
    except mysql.connector.Error as err:
        print("Database error:", err)


# ------------------------------------------------------------
# Function: Delete vehicle record
# ------------------------------------------------------------
def delete_vehicle():
    try:
        vid = int(input("Enter Vehicle ID to delete: "))
        mydb = mysql.connector.connect(host="localhost", user="root", password="toor", database="vehicle_rental")
        mycursor = mydb.cursor()
        query = "DELETE FROM vehicles WHERE vehicle_id = %s"
        mycursor.execute(query, (vid,))
        mydb.commit()

        if mycursor.rowcount > 0:
            print("Vehicle record deleted successfully.")
        else:
            print("No record found with that Vehicle ID.")

        mydb.close()

    except ValueError:
        print("Invalid input type.")
    except mysql.connector.Error as err:
        print("Database error:", err)


# ------------------------------------------------------------
# Function: Main Menu
# ------------------------------------------------------------
def main_menu():
    setup_database()

    while True:
        print("\n----- VEHICLE RENTAL MANAGEMENT SYSTEM -----")
        print("1. Add New Vehicle")
        print("2. View All Vehicles")
        print("3. Search Vehicle by ID")
        print("4. Update Vehicle Details")
        print("5. Delete Vehicle Record")
        print("6. Exit")

        try:
            choice = int(input("Enter your choice (1-6): "))

            if choice == 1:
                add_vehicle()
            elif choice == 2:
                view_vehicles()
            elif choice == 3:
                search_vehicle()
            elif choice == 4:
                update_vehicle()
            elif choice == 5:
                delete_vehicle()
            elif choice == 6:
                print("Exiting program. Thank you!")
                break
            else:
                print("Invalid choice. Please try again.")

        except ValueError:
            print("Please enter a valid numeric choice.")
        except Exception as e:
            print("Unexpected error:", e)


# ------------------------------------------------------------
# Program Entry Point
# ------------------------------------------------------------
if __name__ == "__main__":
    main_menu()