
from student import (
    add_student,
    view_students,
    search_student,
    delete_student,
    count_students
)

while True:
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Count Students")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        delete_student()
    elif choice == "5":
        count_students()
    elif choice == "6":
        print("Thank you!")
        break
    else:
        print("Invalid choice!")


