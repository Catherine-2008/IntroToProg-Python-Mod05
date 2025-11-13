# ------------------------------------------------------------------------------------------ #
# Title: Assignment05
# Desc: This assignment demonstrates using dictionaries, files, and exception handling
# Change Log: (Who, When, What)
#   Catherine Ji, 11/10/2025
# ------------------------------------------------------------------------------------------ #
import _io
import json

# Define the Data Constants
MENU: str = '''
---- Course Registration Program ----
  Select from the following menu:  
    1. Register a Student for a Course.
    2. Show current data.  
    3. Save data to a file.
    4. Exit the program.
----------------------------------------- 
'''
FILE_NAME: str = "Enrollments.json"

# Define the Data Variables
student_first_name: str = ''  # Holds the first name of a student entered by the user.
student_last_name: str = ''  # Holds the last name of a student entered by the user.
course_name: str = ''  # Holds the name of a course entered by the user.
student_dict: dict = {}  # one row of student data
students_table: list = []  # a table of student data
file_obj = _io.TextIOWrapper  # Holds a reference to an opened file.
menu_choice: str = ''  # Hold the choice made by the user.

# When the program starts, read the file data into a list of dictionaries (table)
# Extract the data from the json file
try:
    file_obj = open(FILE_NAME, "r")
    students_table = json.load(file_obj)
    file_obj.close()
except FileNotFoundError as e:
    print("A json file must exist before running this script.")
    print("-----Technical Error Message-----")
    print(e, e.__doc__, type(e), sep='\n')
except Exception as e:
    print("There was a non-specific error.")
    print("-----Technical Error Message-----")
    print(e, e.__doc__, type(e), sep='\n')
finally:
    if not file_obj.closed:
        file_obj.close()

# Present and Process the data
while True:

    # Present the menu of choices
    print(MENU)
    menu_choice = input("What would you like to do? ")

    # Input user data
    if menu_choice == "1":  # This will not work if it is an integer!
        try:
            student_first_name = input("Enter the student's first name: ")
            if not student_first_name.isalpha():
                raise ValueError("The first name must be alphabetic.")

            student_last_name = input("Enter the student's last name: ")
            if not student_last_name.isalpha():
                raise ValueError("The last name must be alphabetic.")

            course_name = input("Please enter the name of the course: ")
            student_dict = {"FirstName":student_first_name,"LastName":
                student_last_name,"CourseName":course_name}
            students_table.append(student_dict)
            print(f"You have registered {student_first_name} {student_last_name}"
                  f" for {course_name}.")
        except ValueError as e:
            print("-----Technical Error Message-----")
            print(e, e.__doc__, type(e), sep='\n')
        except Exception as e:
            print("There was a non-specific error.")
            print("-----Technical Error Message-----")
            print(e, e.__doc__, type(e), sep='\n')

        continue

    # Present the current data
    elif menu_choice == "2":
        # Process the data to create and display a custom message
        if students_table: # If students_table is not empty
            for student in students_table:
                print(f"Student {student["FirstName"]} {student["LastName"]} is "
                      f"enrolled in {student["CourseName"]}")
        else:
            print("Currently, there are no students registered.")
        continue

    # Save the data to a file
    elif menu_choice == "3":
        try:
            file_obj = open(FILE_NAME, "w")
            json.dump(students_table,file_obj)
            file_obj.close()
            print("The following data was saved to file!")
            for student in students_table:
                print(f"Student {student["FirstName"]} {student["LastName"]} is"
                      f" enrolled in {student["CourseName"]}")
        except TypeError as e:
            print("Please check that the data is a valid table of dictionaries.")
            print("-----Technical Error Message-----")
            print(e, e.__doc__, type(e), sep='\n')
        except Exception as e:
            print("There was a non-specific error.")
            print("-----Technical Error Message-----")
            print(e, e.__doc__, type(e), sep='\n')
        finally:
            if not file_obj.closed:
                file_obj.close()

        continue

    # Stop the loop
    elif menu_choice == "4":
        break  # out of the loop

    # Process invalid choice
    else:
        print("Please only choose option 1, 2, 3, or 4")

print("Program Ended")
