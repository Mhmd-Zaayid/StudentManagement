students = []

def add_student():
    name = input("Enter student name: ")
    roll_no = input("Enter roll number: ")
    course = input("Enter course: ")

    student = {
        "name": name,
        "roll_no": roll_no,
        "course": course
    }

    students.append(student)
    print("Student added successfully!")

def view_students():
    if not students:
        print("No students found.")
    else:
        for student in students:
            print(student)

def search_student():
    roll_no = input("Enter roll number: ")

    for student in students:
        if student["roll_no"] == roll_no:
            print("Student found:", student)
            return

    print("Student not found.")

def delete_student():
    roll_no = input("Enter roll number: ")

    for student in students:
        if student["roll_no"] == roll_no:
            students.remove(student)
            print("Student deleted successfully!")
            return

    print("Student not found.")
def count_students():
    print("Total students:", len(students)) 