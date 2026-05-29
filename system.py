import os
students=[]
def add_student( ):
    name=input("Enter name:")
    age=input("Enter age:")
    course=input("Enter course:")
    student={
        "name": name,
        "age": age,
        "course": course

    }
    students.append(student)
    print("student added successifully\n")
def view_student():
    if not students :
        print("No student found\n")
        return
    for i, student in enumerate(students):
        print( f"{i+1}.Name:{student['name']},Age:{student['age']}, Course:{student['course']}")
        print()
def search_student():
    name=input("enter name to search:\n")
    for student in students:
        if student["name"].lower() == name.lower():
            print("Student found:")
            print(student)
            return
        print("student not found\n")
def delete_student():
    name=input("Enter name to delete:")
    for student in students:
        if student["name"].lower()==name.lower():
            students.remove(student)
            print("student deleted\n")
            return
        print("student not found\n")
while True:
    print("===========STUDENT SYSTEM=========")
    print("1. Add student")
    print("2. View student")
    print("3. Searc student") 
    print("4. Delete student") 
    print("5. Exit")
    choice=input("Enter choice:\n")
    os.system("cls")
    if choice =="1":
        add_student()
    elif choice =="2":
        view_student()
    elif choice =="3":
        search_student()
    elif choice =="4":
        delete_student() 
    elif choice =="5":
        print("GOOD BYEE")
        break
    else:
        print("INVALID CHOICE ")    