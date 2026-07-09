#--------------------------------------------------------------------------------
#to search the expenses from the expenses.txt file based on the keyword entered by the user
def search_expense():
    print("Search Expense Module")
#---------------------------------------------------------------------------------
    print("-" * 50)
#--------------------------------------------------------------------------------
# to get the keyword from the user to search for expenses
    keyword = input("Enter the keyword to search(amount, category,payment mode,etc): ")
#--------------------------------------------------------------------------------
#to read the expenses from the expenses.txt file and display the matching expenses to the user
    file = open("expenses.txt", "r")
    lines = file.readlines()
    found = False
    for line in lines:
        if keyword.lower() in line.lower():
            found = True
            line = line.strip()
            expense_id, amount, category, payment_mode, description = line.split(",")
            print("-" * 50)
            print("ID :", expense_id)
            print("Amount :", amount)
            print("Category :", category)
            print("Payment Mode :", payment_mode)
            print("Description :", description)
            print("-" * 50)
    if not found:
        print("No matching expenses found.")
# to close the file after reading the expenses
    file.close()
#-----------------------------------------------------------------------------------