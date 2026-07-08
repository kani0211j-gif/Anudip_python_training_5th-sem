# Program to Calculate Area of Triangle using Heron's Formula
# Exception Handling Program
#_------------------------------------------------------------------
try:

    # Taking input of three sides from user
    a = float(input("Enter first side: "))
    b = float(input("Enter second side: "))
    c = float(input("Enter third side: "))
#-------------------------------------------------------------------
    # Checking whether sides are positive or not
    if a <= 0 or b <= 0 or c <= 0:
        print("Triangle sides must be greater than zero.")

    # Checking Triangle Inequality Theorem
    elif (a + b <= c) or (a + c <= b) or (b + c <= a):
        print("Invalid Triangle! Sides cannot form a triangle.")

    else:

        # Calculating semi-perimeter
        s = (a + b + c) / 2

        # Calculating area using Heron's Formula
        area = (s * (s - a) * (s - b) * (s - c)) ** 0.5
#---------------------------------------------------------------------
        # Displaying area
        print("Area of Triangle =", area)
#-------------------------------------------------------------------
# Handling non-numeric input
except ValueError:
    print("Please enter numeric values only.")

# This block will always execute
finally:
    print("Triangle area calculation process completed.")
#--------------------------------------------------------------------
#output will be
'''
Enter first side: 3
Enter second side: 5
Enter third side: 6
Area of Triangle = 7.483314773547883
Triangle area calculation process completed.'''