students = []

def add_student():
    roll = input("Enter Roll Number: ")
    name = input("Enter Name: ")
    marks = input("Enter Marks: ")
    student = {"roll": roll, "name": name, "marks": marks}
    students.append(student)
    print(f"Student {name} added successfully!\n")

def display_students():
    if not students:
        print("No students found!\n")
        return
    print("List of Students:")
    for student in students:
        print(f"Roll: {student['roll']}, Name: {student['name']}, Marks: {student['marks']}")
    print()

def search_student():
    roll = input("Enter Roll Number to search: ")
    for student in students:
        if student["roll"] == roll:
            print(f"Student Found: Roll: {student['roll']}, Name: {student['name']}, Marks: {student['marks']}\n")
            return
    print("Student not found!\n")

def update_student():
    roll = input("Enter Roll Number to update: ")
    for student in students:
        if student["roll"] == roll:
            student["name"] = input("Enter new Name: ")
            student["marks"] = input("Enter new Marks: ")
            print("Student updated successfully!\n")
            return
    print("Student not found!\n")

def delete_student():
    roll = input("Enter Roll Number to delete: ")
    for student in students:
        if student["roll"] == roll:
            students.remove(student)
            print("Student deleted successfully!\n")
            return
    print("Student not found!\n")

def main():
    while True:
        print("----- Student Management System -----")
        print("1. Add Student")
        print("2. Display Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")
        choice = input("Enter your choice (1-6): ")
        print()
        if choice == "1":
            add_student()
        elif choice == "2":
            display_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            update_student()
        elif choice == "5":
            delete_student()
        elif choice == "6":
            print("Exiting Student Management System. Goodbye!")
            break
        else:
            print("Invalid choice! Please try again.\n")

if __name__ == "__main__":
    main()
