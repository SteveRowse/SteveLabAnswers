# ------------------------------------------------------------------------------------------ #
# Title: Working with Lists and Files
# Desc: Shows how work with lists and files when using a table of data
# Change Log: (Who, When, What)
#   <Steve Rowse>,<02/17/2026>,Created Script
# ------------------------------------------------------------------------------------------ #
# Define the program's data
#constants
FILE_NAME: str = 'MyLabData.txt'

MENU: str = '''
---- Student GPAs ------------------------------
  Select from the following menu:  
    1. Show current student data. 
    2. Enter new student data.
    3. Save data to a file.
    4. Exit the program.
-------------------------------------------------- 
'''
#variables
'''
student_first_name: str = ''
student_last_name: str = ''
student_gpa: float = 0.0
message: str = ''
menu_choice: str = ''
'''
student_data: list = []  # one row of student data
student_table: list = []  # a table of student data

file = None  # Not using type hint helps PyCharm, so we won't use it going forward

# When the program starts, read the file data into a list of lists (table)
file = open(FILE_NAME, 'r') #set to read
for row in file.readlines(): #starts a loop until all rows are read
    student_data = row.split(',') #seperates data by commas
    student_data = [student_data[0], student_data[1], float(student_data[2].strip())]
    student_table.append(student_data) #continues to add to memory file student data
file.close()
# TEST print(student_table) PASS CHECK

#Create a while loop that continues to run the input code until the break command is encountered.
#Print out a menu of options and ask the user to make a choice each time the loop repeats.
while True:
    print(MENU)
    menu_choice = input("enter your choice: ")
    #print()

    if menu_choice == "1":
        # display a the data
        print("-"*50) # no idea what this is - print 50 hyphons.. why? - just looks nice
        for student in student_table:
            if student[2] >= 4.0:
                message = " {} {} earned an A with a {:.2f} GPA"
            elif student[2] >= 3.0:
                message = " {} {} earned a B with a {:.2f} GPA"
            elif student[2] >= 2.0:
                message = " {} {} earned a C with a {:.2f} GPA"
            elif student[2] >= 1.0:
                message = " {} {} earned a D with a {:.2f} GPA"
            else:
                message = " {} {}'s {:.2f} GPA was not a passing grade"

            print(message.format(student[0], student[1], student[2]))
        print("-"*50)
        continue
    elif menu_choice == "2":
        student_first_name = input("Enter student first name: ")
        student_last_name = input("Enter student last name: ")
        student_gpa = float(input("Enter student GPA: "))
        student_data = [student_first_name, student_last_name, student_gpa] #makes student_data into a list from input
        student_table.append(student_data) # takes student table and adds studen_data to it
        continue
    elif menu_choice == "3":
        file = open(FILE_NAME, 'w') #opens "FILE_NAME" which is MyLabData.txt'
        for student in student_table: # student is a new variable used in next line like a placeholder "in" is a operator
            file.write(f'{student[0]}, {student[1]}, {student[2]}\n')
        file.close()
        print('data saved to file')
        continue

    else:
        print('good bye')
        exit


'''
# Repeat the follow tasks
        # Process the data to create and display a custom messages
        # Save the data to the file
        # out of the while loop
'''