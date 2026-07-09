#--------------------------------------------------------------------------------
#to view the expenses from the expenses.txt file
def view_expense():
    print("View Expense Module")
#---------------------------------------------------------------------------------
#to read the expenses from the expenses.txt file and display them to the user
    file = open("expenses.txt", "r")
    lines = file.readlines()

    if len(lines) == 0:
        print("No expenses found! Please add an expense first.")
    else:
        for line in lines:
            line = line.strip()
            expense_id, amount, category, payment_mode, description = line.split(",")
            print("-" * 50)
            print("ID :", expense_id)
            print("Amount :", amount)
            print("Category :", category)
            print("Payment Mode :", payment_mode)
            print("Description :", description)
            print("-" * 50)
    file.close()
#---------------------------------------------------------------------------------