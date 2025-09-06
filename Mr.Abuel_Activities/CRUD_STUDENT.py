students = []

def generate_id():
    return len(students) + 1

def add_student(Name, Age, Address, Strand, Course, School):
    student = {
        "ID": generate_id(),
        "Name": Name,
        "Age": Age,
        "Address": Address,
        "Strand": Strand,
        "Course": Course,
        "School": School
    }
    students.append(student)
    print(f"Student {Name} Added Successfully!")

def view_student():
    if not students:
        print("No Student Exists")
        return
    print("\nStudent Records")
    for student in students:
        print(f"ID: {student['ID']}, Name: {student['Name']}, Age: {student['Age']}, Address: {student['Address']}, Strand: {student['Strand']}, Course: {student['Course']}, School: {student['School']}")

def update_student(Student_Id, Name, Age, Address, Strand, Course, School):
    for student in students:
        if student["ID"] == Student_Id:
            student["Name"] = Name
            student["Age"] = Age
            student["Address"] = Address
            student["Strand"] = Strand
            student["Course"] = Course
            student["School"] = School
            print(f"Student ID {Student_Id} Updated Successfully!")
            return
    print("Student not Found!")

def delete_student(Student_Id):
    global students
    new_students = [student for student in students if student["ID"] != Student_Id]
    if len(new_students) != len(students):
        students[:] = new_students
        print(f"Student ID {Student_Id} Deleted Successfully")
    else:
        print("Student not Found!")

def search_student():
    if not students:
        print("No Student Exists to Search")
        return

    print("\nSearch Student")
    criteria = input("Search by (1) ID or (2) Name? Enter 1 or 2: ")

    if criteria == "1":
        try:
            id_search = int(input("Enter Student ID: "))
        except ValueError:
            print("Invalid ID!")
            return

        for student in students:
            if student["ID"] == id_search:
                print(f"Found: ID: {student['ID']}, Name: {student['Name']}, Age: {student['Age']}, Address: {student['Address']}, Strand: {student['Strand']}, Course: {student['Course']}, School: {student['School']}")
                return
        print("Student Not Found!")

    elif criteria == "2":
        name_search = input("Enter Name to Search: ").lower()
        found = False
        for student in students:
            if student["Name"].lower() == name_search:
                print(f"Found: ID: {student['ID']}, Name: {student['Name']}, Age: {student['Age']}, Address: {student['Address']}, Strand: {student['Strand']}, Course: {student['Course']}, School: {student['School']}")
                found = True
        if not found:
            print("Student Not Found!")
    else:
        print("Invalid Choice")

def StudentMenu():
    while True:
        print("\nStudent Record System")
        print("1. Add Student")
        print("2. View Students")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Search Student")
        print("6. Exit")
        Choice = input("Input: ")

        if Choice == "1":
            Name = input("Enter Student Name: ")
            Age = input("Enter Student Age: ")
            Address = input("Enter Student Address: ")
            Strand = input("Enter Student Strand: ")
            Course = input("Enter Student Course: ")
            School = input("Enter Student School: ")
            add_student(Name, Age, Address, Strand, Course, School)

        elif Choice == "2":
            view_student()

        elif Choice == "3":
            view_student()
            try:
                Student_Id = int(input("Enter Student ID to Update: "))
            except ValueError:
                print("Invalid ID!")
                continue
            Name = input("Enter New Name: ")
            Age = input("Enter Student Age: ")
            Address = input("Enter Student Address: ")
            Strand = input("Enter Student Strand: ")
            Course = input("Enter Student Course: ")
            School = input("Enter Student School: ")
            update_student(Student_Id, Name, Age, Address, Strand, Course, School)

        elif Choice == "4":
            try:
                Student_Id = int(input("Enter Student ID to Delete: "))
            except ValueError:
                print("Invalid ID!")
                continue
            delete_student(Student_Id)

        elif Choice == "5":
            search_student()

        elif Choice == "6":
            print("Exiting... Bye!")
            break

        else:
            print("Invalid Choice, Try Again...")

StudentMenu()