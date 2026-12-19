from database import create_table, add_student, view_students

create_table()





students = []
while True:
    choice = input("Enter your choice: ")

    print("Your choice is:", choice)

    if choice == "1":
      add_student()


    elif choice == "2":
    view_students()

    elif choice == "3":
        print("You selected Search Student")
        search_id = int(input("Enter Student ID to search: "))
        for student in students :
            

            if student["id"] == search_id:
                print("Student found: ", student)
                break
        else :
                print("Student not found")

    elif choice == "4":
        print("You selected Update Marks")
        update_id = int(input("Enter Student ID to search: "))

        for student in students :
            if student["id"] == update_id :
                new_marks = int(input("Enter New Marks: "))
                student["marks"] = new_marks
                print("Marks updated successfully!")
                break
        else :
            print("Student not found!")

    elif choice == "5":
        print("You selected Delete Student")
        delete_id = int(input("Enter Student ID to delete: "))

        for student in students :
            if student["id"]==delete_id :
                students.remove(student)
                print("Successfully removed")
                break
        else :
            print("Student not found!")

    elif choice == "6":
        print("Exiting...")
        break

    else:
        print("Invalid Choice! Please try again.")

     
      