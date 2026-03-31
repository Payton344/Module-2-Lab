#  Payton Sales
#  3 / 28 / 2026
#  
#  Module 2 Lab - Case Study: if...else and while
#  MO2_Lab.py
#  This program is designed to take student's first & last names, along with their GPA,
#  in order to see whether or not they qualified for the Dean's List or Honor Roll.


while True:

    #Clear line
    print()

    #Ask user for student's last name
    print("Enter 'ZZZ' to quit.  ")
    student_lastname = input("Please enter the student's last name > ")

    #Check close program condition
    if student_lastname == 'ZZZ':
        print("You have chosen to exit the program. ")
        print("Closing now... ")
        print()
        break

    #Ask user for student's first name
    student_firstname = input("Please enter the student's first name > ")

    #Ask user for student's GPA
    student_gpa = float(input("Please enter the student's GPA > "))


    #If else loop checks for student's achievements
    if student_gpa >= 3.5:
        print(student_firstname, student_lastname, " has made the Dean's list! ")

    elif student_gpa >= 3.25:
        print(student_firstname, student_lastname, " has made the Honor Roll! ")

    else:
        print(student_firstname, student_lastname, " has not made the Dean's list or Honor Roll. \n")
