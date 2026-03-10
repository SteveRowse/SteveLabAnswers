# ------------------------------------------------------------------------------------------ #
# Title: Working with collections
# Desc: Shows how work with lists to represent a table of data
# Change Log: (Who, When, What)
#   <Steve Rowse>,<current date>,Created Script
# ------------------------------------------------------------------------------------------ #
from getpass import GetPassWarning

# Define the program's data
menu ='''
---- Student GPAs -----------------------
  Select from the following menu:
    1. Enter new student data
    2. Show current student data
    3. Exit the program
-----------------------------------------
'''
student_first_name: str = ''
student_last_name: str = ''
student_gpa: float = 0.0
message: str = ''
menu_choice: str = ''

student_data: list = []  # one row of student data
students: list = []  # a table of student data

# Repeat the follow tasks
while True:
    print(menu)
    menu_choice = input("Enter your menu choice: ")
    if menu_choice == '1':
        student_first_name: str = input('enter student first name')
        student_last_name: str = input('enter student last name')
        student_gpa = float(input('enter student GPA: '))

        student_data = [student_first_name, student_last_name, student_gpa]
        students.append(student_data)

    elif menu_choice == '2':
            for student in students:
                if student[2] >= 4.0:
                    message = "{} {} earned am A with a {:.2f}"
                elif student[2] <= 3.0:
                    message = "{} {} earned a B with a {:.2f}"
                elif student[2] >= 2.0:
                    message = "{} {} earned a C with a {:.2f}"
                elif student[2] >= 1.0:
                    message = "{} {} earned a D with a {:.2f}"

                else:
                    message = "{} {}'s {:.2f} GPA was not a passing grade"

                print(message.format(student[0], student[1], student[2]))

    elif menu_choice == "3":
        break  # out of the while loop







