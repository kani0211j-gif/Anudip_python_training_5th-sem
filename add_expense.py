from validation import validate_amount, validate_category, validate_payment_mode, validate_description
def add_expense():
    print("Add Expense Module running ")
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

    while True:
        amount = input("Enter Amount: ")

        if validate_amount(amount):
            amount = float(amount)
            break
        else:
            print("Invalid amount! Please try again.")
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

    description = input("Enter Description (Optional): ")  

    category = categories[int(category) - 1]
    payment_mode = payment_modes[int(payment_mode) - 1]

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

    file = open("expenses.txt", "a")
    file.write(f"{expense_id},{amount},{category},{payment_mode},{description}\n")
    file.close()
    print("Expense added successfully!")
