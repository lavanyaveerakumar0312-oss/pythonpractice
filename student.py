class Student:

    def __init__(self, student_id, name, age, department, marks):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.department = department
        self.marks = marks

    def display(self):
        print("\nStudent ID:", self.student_id)
        print("Name:", self.name)
        print("Age:", self.age)
        print("Department:", self.department)
        print("Marks:", self.marks)


students = []

n = int(input("Enter number of students: "))
for i in range(n):
    print("\nEnter Student Details")

    try:

        student_id = input("Enter Student ID: ")

        for s in students:
            if s.student_id == student_id:
                raise Exception("Duplicate Student ID!")

        name = input("Enter Student Name: ")

        age = int(input("Enter Age: "))

        if age <= 0:
            raise ValueError("Age must be greater than zero")

        marks = float(input("Enter Marks: "))

        if marks < 0 or marks > 100:
            raise ValueError("Marks must be between 0 and 100")

        department = input("Enter Department: ")

        s = Student(student_id, name, age, department, marks)

        students.append(s)

        print("Student Added Successfully!")

    except ValueError as e:
        print("Invalid Input:", e)

    except Exception as e:
        print("Error:", e)


# Searching student using ID

search_id = input("\nEnter Student ID to search: ")

found = False

for s in students:

    if s.student_id == search_id:
        print("\nStudent Found!")
        s.display()
        found = True
        break

if not found:
    print("Student Not Found!")


# Displaying all students

print("\n===== ALL STUDENT DETAILS =====")

for s in students:
    s.display()


# Calculating average marks

if len(students) > 0:

    total = 0

    for s in students:
        total += s.marks

    average = total / len(students)

    print("\nAverage Marks:", average)


# Finding students with highest marks

if len(students) > 0:

    highest_marks = students[0].marks

    for s in students:

        if s.marks > highest_marks:
            highest_marks = s.marks

    print("\n===== HIGHEST SCORING STUDENTS =====")

    for s in students:

        if s.marks == highest_marks:
            s.display()

        elif s.marks < highest_marks:
            pass

        else:
            pass


# Storing student information in a file

f = open("students.txt", "w")

for s in students:

    f.write(str(s.student_id) + ",")
    f.write(s.name + ",")
    f.write(str(s.age) + ",")
    f.write(s.department + ",")
    f.write(str(s.marks) + "\n")

f.close()

print("\nStudent information saved successfully!")