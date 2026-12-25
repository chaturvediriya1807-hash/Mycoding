def add_student() :
  try:
     name = input("Enter student name: ")
     marks = int(input("Enter student marks: "))

     if marks < 0 or marks > 100:
        print("Invalid marks!")

     else:
         with open("students.txt", "a") as file:
            file.write(f"Name: {name}\n")
            file.write(f"Marks: {marks}\n")
            file.write("----------------\n")

         print("Student details saved successfully!")

  except ValueError:
     print("Please enter marks in numbers only!")


def view_student() :
    print("\n--- All Student Records ---")

    try:
        with open("students.txt", "r") as file:
            content = file.read()

            if content:
                print(content)
            else:
                print("No student records found!")

    except FileNotFoundError:
        print("Student records file does not exist!")

while True :
    print("\n--- Student Marks Manager ---")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1" :
       add_student()

    elif choice == "2":
        view_student()

    elif choice == "3" :
        print("Exiting...")
        break
    else :
        print("Invalid Choice!")