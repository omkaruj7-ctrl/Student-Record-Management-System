# Student Record Management System using Student ID

students = {}

# Add Student
def add_student():
    student_id = input("Enter Student ID: ")

    if student_id in students:
        print("Student ID already exists!\n")
        return

    students[student_id] = {
        "Name": input("Enter Name: "),
        "Age": input("Enter Age: "),
        "Subject": input("Enter Subject: "),
        "Marks": input("Enter Marks: ")
    }

    print("Student record added successfully!\n")


# View Students
def view_students():
    if not students:
        print("No student records available.\n")
        return

    print("\n===== Student Records =====")

    for sid, data in students.items():
        print(f"\nStudent ID: {sid}")

        for key, value in data.items():
            print(f"{key}: {value}")


# Search Student
def search_student():
    student_id = input("Enter Student ID to search: ")

    if student_id in students:
        print("\nStudent Found:")

        for key, value in students[student_id].items():
            print(f"{key}: {value}")

    else:
        print("Student not found!\n")


# Update Student
def update_student():
    student_id = input("Enter Student ID to update: ")

    if student_id in students:

        students[student_id]["Name"] = input("Enter New Name: ")
        students[student_id]["Age"] = input("Enter New Age: ")
        students[student_id]["Subject"] = input("Enter New Subject: ")
        students[student_id]["Marks"] = input("Enter New Marks: ")

        print("Student record updated successfully!\n")

    else:
        print("Student not found!\n")


# Delete Student
def delete_student():
    student_id = input("Enter Student ID to delete: ")

    if student_id in students:
        del students[student_id]
        print("Student deleted successfully!\n")

    else:
        print("Student not found!\n")


# Main Menu
while True:

    print("===== Student Record Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        update_student()

    elif choice == "5":
        delete_student()

    elif choice == "6":
        print("Exiting Program...")
        break

    else:
        print("Invalid choice! Please try again.\n")