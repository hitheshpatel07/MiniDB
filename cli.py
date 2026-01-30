from engine import Database

db = Database()

while True:
    print("\n===== MINI DATABASE ENGINE =====")
    print("1. CREATE TABLE")
    print("2. INSERT")
    print("3. SELECT")
    print("4. EXIT")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Table name: ")
        cols = input("Columns (comma separated): ").split(",")
        db.create_table(name.strip(), [c.strip() for c in cols])

    elif choice == "2":
        name = input("Table name: ")
        values = input("Values (comma separated): ").split(",")
        db.insert(name.strip(), [v.strip() for v in values])

    elif choice == "3":
        name = input("Table name: ")
        db.select(name.strip())

    elif choice == "4":
        print("Exiting MiniDB.")
        break

    else:
        print("Invalid choice.")
