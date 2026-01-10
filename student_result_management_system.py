# Student Result Management System

students = {}

def add_student(name, score):
    students[name] = score

def display_results():
    print("Student Results")
    print("----------------")
    for name, score in students.items():
        print(f"{name}: {score}")

# Sample data
add_student("John", 85)
add_student("Mary", 90)
add_student("David", 78)

display_results()
