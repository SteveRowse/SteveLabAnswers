# ------------------------------------------------------------------------------------------ #
# Title: Working with Lists and Files
# Desc: Shows how work with lists and files when using a table of data
# Change Log: (Who, When, What)
#   <Steve Rowse>,<02/17/2026>,Created Script
# ------------------------------------------------------------------------------------------ #
from Mod04lab04_sr import menu_choice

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
FILENAME = ('MyLabData.txt')
student_first_name = input('Enter your first name: ')
student_last_name = input('Enter your last name: ')
student_gpa = float(input('Enter your GPA: '))
message: str = ''
menu_choice: str = ''
student_data: list = [] # one row of data
student_table: list = [] #a table of data
file = None
