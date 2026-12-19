def add_student():
    print("Add Student Section")

def search_student():
    print("Search Student Section")

def view_students():
    print("View All Students")


while True:
    print("\n--- Student Management System ---")
    print("1. Add Student")
    print("2. Search Student")
    print("3. View Students")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        search_student()

    elif choice == "3":
        view_students()

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid choice!")