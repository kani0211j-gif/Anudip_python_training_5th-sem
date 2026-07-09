# to import the validation functions from validation.py
from validation import validate_amount, validate_category, validate_payment_mode, validate_description
#---------------------------------------------------------------------------------------------------
#To add an expense to the expenses.txt file
def add_expense():
    print("Add Expense Module running ")
#-----------------------------------------------------------------------------------------------
# lists of categories and payment modes for the user to choose from
    categories = [
    "Food",
    "Travel",
    "Shopping",
    "Bills",
    "Entertainment",
    "Grocery",
    "Other"]

    payment_modes = [
    "Cash",
    "Credit Card",
    "Debit Card",
    "UPI",
    "Net Banking",
    "Other"]
#------------------------------------------------------------------------------------------------
# loop to get valid amount, category, payment mode and description from the user
    while True:
        amount = input("Enter Amount: ")

        if validate_amount(amount):
            amount = float(amount)
            break
        else:
            print("Invalid amount! Please try again.")
#tO get valid category from the user
#------------------------------------------------------------------------------------
    while True:
          print("\nSelect Category")
          print("1. Food")
          print("2. Travel")
          print("3. Shopping")
          print("4. Bills")
          print("5. Entertainment")
          print("6. Grocery")
          print("7. Other")

          category = input("Enter your choice: ")

          if validate_category(category):
             break
          else:
               print("Invalid category! Please try again.")
#-------------------------------------------------------------------------------------
# to get valid payment mode from the user
    while True:
        print("\nSelect Payment Mode")
        print("1. Cash")
        print("2. Credit Card")
        print("3. Debit Card")
        print("4. UPI")
        print("5. Net Banking")
        print("6. Other")

        payment_mode = input("Enter your choice: ")

        if validate_payment_mode(payment_mode):
            break
        else:
            print("Invalid payment mode! Please try again.")
#-------------------------------------------------------------------------------------------
#to add an optional description for the expense

    description = input("Enter Description (Optional): ")  
#----------------------------------------------------------------------------------
# to get the category and payment mode from the lists based on the user's choice
    category = categories[int(category) - 1]
    payment_mode = payment_modes[int(payment_mode) - 1]
#-----------------------------------------------------------------------------------------
# to generate a unique expense ID based on the last expense ID in the expenses.txt file
    try:
        file = open("expenses.txt", "r")
        lines = file.readlines()

        if len(lines) == 0:
            expense_id = 1
        else:
            last_line = lines[-1]
            last_id = last_line.strip().split(",")[0]
            expense_id = int(last_id) + 1
            file.close()

    except FileNotFoundError:
        expense_id = 1
#-----------------------------------------------------------------------------------------
# to write the expense details to the expenses.txt file
    file = open("expenses.txt", "a")
    file.write(f"{expense_id},{amount},{category},{payment_mode},{description}\n")
    file.close()
#=====================================================================================
    print("Expense added successfully!")
#------------------------------------------------------------------------------------