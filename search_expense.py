def search_expense():
    print("Search Expense Module")
    print("-" * 50)
    keyword = input("Enter the keyword to search(amount, category,payment mode,etc): ")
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
    file.close()