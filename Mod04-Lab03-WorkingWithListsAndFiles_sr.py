# ------------------------------------------------------------------------------------------ #
# Title: Working with Lists and Files
# Desc: Shows how work with lists and files when using a table of data
# Change Log: (Who, When, What)
#   <Steve Rowse>,<02/17/2026>,Created Script
# ------------------------------------------------------------------------------------------ #

# Define the program's data

# When the program starts, read the file data into a list of lists (table)
# Extract the data from the file
    # Transform the data from the file
    # Load it into our collection (list of lists)

# Repeat the follow tasks
        # Process the data to create and display a custom messages
        # Save the data to the file
        # out of the while loop

MENU: str = '''
---- Student GPAs ------------------------------
  Select from the following menu:  
    1. Show current student data. 
    2. Enter new student data.
    3. Save data to a file.
    4. Exit the program.
-------------------------------------------------- 
'''
FILENAME = 'MyLabData.txt'

#student_first_name = input('Enter your first name: ')
#student_last_name = input('Enter your last name: ')
#student_gpa = float(input('Enter your GPA: '))
#message: str = ''
#menu_choice: str = ''
#student_data: list = [] # one row of data
#student_table: list = [] #a table of data
file = None

#create a loop to read all the lines of data in the file
for each_line in file.readlines(): #each_line is a variable so for "each" each_line" read it
    #now change data to be usable
    student_data = each_line.split(',') # seperate the data that was read by ,s
    #for the data read which is named "student_data" format it in this way "seperate by ,s and make [2] indicie a float
    # and strip of anything past it
    student_data = [student_data[0], student_data[1], float(student_data[2].strip())]
    #add the newly formated data (student_data) to "student_table" (append)
    student_table.append(student_data)
file.close()

while True:
    print(MENU)
    menu_choice = input("enter your choice: ")
    print()

    if menu_choice == "1":
        # display a the data
        print("-"*50) # no idea what this is
        for student_data in student_table:
            if student_data[2] >= 4.0:
                message = " {} {} earned an A with a {:.2f} GPA"
            elif student_data[2] >= 3.0:
                message = " {} {} earned a B with a {:.2f} GPA"
            elif student_data[2] >= 2.0:
                message = " {} {} earned a C with a {:.2f} GPA"
            elif student_data[2] >= 1.0:
                message = " {} {} earned a D with a {:.2f} GPA"
            else:
                message = " {} {}'s {:.2f} GPA was not a passing grade"

            print(message.format(student_data[0], student_data[1], student_data[2]))
        print("-"*50)
        continue

    elif menu_choice == "2":
        # Input the data
        student_first_name = input("What is the student's first name? ")
        student_last_name = input("What is the student's last name? ")
        student_gpa = float(input("What is the student's GPA? "))
        student_data = [student_first_name, student_last_name, student_gpa]
        student_table.append(student_data)
        continue

    elif menu_choice == "3":
        #  Save the data to the file
        file = open(FILE_NAME, "w")
        for student in student_table:
            file.write(f"{student[0]},{student[1]},{student[2]}\n")
        file.close()
        print("Data Saved!")
        continue

    elif menu_choice == "4":
        # Exit the program
        break  # out of the while loop
