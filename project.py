class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def display(self):
        print("Name:", self.name, "\n Marks:", self.marks)

students = []

def add_student():
    name = input("Enter name: ")
    marks = int(input("Enter marks: "))
    students.append(Student(name, marks))
    print("Student added successfully")

def view_students():
    if not students:
        print("No students available")
    else:
        for s in students:
            s.display()

def search_student():
    if not students:
        print("No students available")
        return

    name = input("Enter name to search: ")
    found = False

    for s in students:
        if s.name.lower() == name.lower():
            s.display()
            found = True
            break

    if not found:
        print("Student not found")

def delete_student():
    if not students:
        print("No students available")
        return

    name = input("Enter name to delete: ")
    found = False

    for s in students:
        if s.name.lower() == name.lower():
            students.remove(s)
            print("Student deleted successfully")
            found = True
            break

    if not found:
        print("Student not found")

while True:
    print("1.Add ")
    print("2.View")
    print("3.Search ")
    print("4.Delete")
    print("5.Exit")

    choice = input("Enter choice: ") 
    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        delete_student()
    elif choice == "5":
        print("Thank you")
        break
    else:
        print("Invalid choice")