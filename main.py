"""
=========================================
    STUDENT MANAGEMENT SYSTEM
=========================================

===== MAIN MENU =====

1. Add Student
2. View Students
3. Search Student
4. Delete Student
5. Statistics
6. Exit

Enter your choice: 1

----- ADD STUDENT -----

Enter Name: Jaspreet Singh
Enter Roll Number: 101
Enter Age: 20
Enter Marks: 85

Student Added Successfully!

=========================================

Enter your choice: 1

----- ADD STUDENT -----

Enter Name: Rahul Kumar
Enter Roll Number: 102
Enter Age: 21
Enter Marks: 92

Student Added Successfully!

=========================================

Enter your choice: 2

----- STUDENT RECORDS -----

Name : Jaspreet Singh
Roll : 101
Age  : 20
Marks: 85

-------------------------

Name : Rahul Kumar
Roll : 102
Age  : 21
Marks: 92

=========================================

Enter your choice: 3

----- SEARCH STUDENT -----

Enter Name: jas

Student Found!

Name : Jaspreet Singh
Roll : 101
Age  : 20
Marks: 85

=========================================

Enter your choice: 4

----- DELETE STUDENT -----

Enter Roll Number: 101

Student Deleted Successfully!

=========================================

Enter your choice: 5

----- STATISTICS -----

Total Students : 1

Highest Marks : 92

Lowest Marks : 92

Average Marks : 92.0

=========================================

Enter your choice: 6

Exiting Program...

Thank You For Using
Student Management System

=========================================
"""

import csv


with open("students.csv","a+",newline="")as file:
    file.seek(0)
    if file.read()=="":
        writer=csv.writer(file)
        writer.writerow(["Name","Roll","Age","Marks"])
def add_student():
    with open("students.csv","a",newline="")as file:
        writer=csv.writer(file)
        name=input("Enter your name:")
        roll=int(input("Enter your Roll Number:"))
        age=int(input("Enter your Age:"))
        marks=float(input("Enter your Marks:"))
        writer.writerow([name,roll,age,marks])
        print("Record Saved Successfully!")
def search_student():
    try:
        found=False
        search=input("Enter the details you want to view:")
        with open("students.csv","r")as file:
            reader=csv.reader(file)
            for row in reader:
                for i in range(len(row)):
                    if search.lower() in row[i].lower():
                        print("Name:",row[0])
                        print("Roll:",row[1])
                        print("Age:",row[2])
                        print("Marks:",row[3])
                        found=True
            if not found:
                print("Student Not Found!")
    except ValueError:
        print("Please enter a valid string or number!")
def view_student():
    with open("students.csv","r")as file:
        reader=csv.reader(file)
        print("\n-----STUDENTS RECORD-----")
        for row in reader:

            print("Name:",row[0])
            print("Roll:", row[1])
            print("Age:", row[2])
            print("Marks:", row[3])
            print("\n---------------------")

def delete_student():

    roll_to_delete = input("Enter Roll Number to delete: ")

    remaining_students = []

    found = False

    with open("students.csv", "r") as file:

        reader = csv.reader(file)

        for row in reader:

            # Keep header row
            if row[0] == "Name":
                remaining_students.append(row)
                continue

            if row[1] == roll_to_delete:

                found = True

                print("Student Deleted Successfully!")

            else:

                remaining_students.append(row)

    with open("students.csv", "w", newline="") as file:

        writer = csv.writer(file)

        writer.writerows(remaining_students)

    if not found:

        print("Student Not Found!")
def statistics():

    marks = []

    passed = 0
    failed = 0

    with open("students.csv", "r") as file:

        reader = csv.reader(file)

        for row in reader:

            if row[0] == "Name":
                continue

            mark = float(row[3])

            marks.append(mark)

            if mark >= 33:
                passed += 1
            else:
                failed += 1

    if len(marks) == 0:

        print("No student records found!")
        return

    print("\n----- STATISTICS -----")

    print("Total Students :", len(marks))

    print("Highest Marks  :", max(marks))

    print("Lowest Marks   :", min(marks))

    print("Average Marks  :", round(sum(marks)/len(marks), 2))

    print("Passed Students:", passed)

    print("Failed Students:", failed)
while True:
    try:
        print("\n=============================")
        print("\n STUDENT MANAGEMENT SYSTEM")
        print("\n=============================")
        print("1.Add Student")
        print("2.View Students")
        print("3.Search Student")
        print("4.Delete Student")
        print("5.Statistics")
        print("6.Exit")
        choice=int(input("Enter your choice:"))
        if choice==1:
            add_student()
        elif choice==2:
            view_student()
        elif choice==3:
            search_student()
        elif choice==4:
            delete_student()
        elif choice==5:
            statistics()
        elif choice==6:
            print("Thankyou for using the program!")
            break
        else:
            print("Please enter a valid number!")
            break
    except ValueError:
        print("Enter numerics only!")