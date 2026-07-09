# to generate the report of expenses from the expenses.txt file
def generate_report():
    print("Generate Report")
    print("-" * 50)
#---------------------------------------------------------------------
    # Read File
    file = open("expenses.txt", "r")
    lines = file.readlines()
    file.close()
#------------------------------------------------------------------------------
    # Check if file is empty
    if len(lines) == 0:
        print("No Expense Records Found.")
        return
#-----------------------------------------------------------------------------
    # Initialize Variables
    total_expense = 0
    total_records = len(lines)

    category_total = {}
#-------------------------------------------------------------------------------------
    # Read First Record
    first_line = lines[0]
    expense_id, amount, category, payment_mode, description = first_line.strip().split(",")

    amount = float(amount)
#-----------------------------------------------------------------------------------
    highest_amount = amount
    lowest_amount = amount
# list to store the highest and lowest expense details
    highest_expense = (
        expense_id,
        amount,
        category,
        payment_mode,
        description
    )
#--------------------------------------------------------------------------------
# list to store the lowest expense details
    lowest_expense = (
        expense_id,
        amount,
        category,
        payment_mode,
        description
    )
#-------------------------------------------------------------------------------
    # Loop Through All Records
    for line in lines:

        expense_id, amount, category, payment_mode, description = line.strip().split(",")

        amount = float(amount)

        # Total Expense
        total_expense += amount
#------------------------------------------------------------------------------
        # Highest Expense
        if amount > highest_amount:
            highest_amount = amount
            highest_expense = (
                expense_id,
                amount,
                category,
                payment_mode,
                description
            )
#-------------------------------------------------------------------------------
        # Lowest Expense
        if amount < lowest_amount:
            lowest_amount = amount
            lowest_expense = (
                expense_id,
                amount,
                category,
                payment_mode,
                description
            )
#-------------------------------------------------------------------------------
        # Category Wise Total
        if category not in category_total:
            category_total[category] = amount
        else:
            category_total[category] += amount
#--------------------------------------------------------------------------------
    # Print Report
    print("\n========== Expense Report ==========")
    print("Total Records :", total_records)
    print("Total Expense :", total_expense)
#--------------------------------------------------------------------------------
    print("\nHighest Expense")
    print("-" * 30)
    print("ID :", highest_expense[0])
    print("Amount :", highest_expense[1])
    print("Category :", highest_expense[2])
    print("Payment Mode :", highest_expense[3])
    print("Description :", highest_expense[4])
#---------------------------------------------------------------------------------
    print("\nLowest Expense")
    print("-" * 30)
    print("ID :", lowest_expense[0])
    print("Amount :", lowest_expense[1])
    print("Category :", lowest_expense[2])
    print("Payment Mode :", lowest_expense[3])
    print("Description :", lowest_expense[4])
#--------------------------------------------------------------------------------
    print("\nCategory Wise Expense")
    print("-" * 30)
# to print the category wise total expense to the user
    for key, value in category_total.items():
        print(key, ":", value)
#-----------------------------------------------------------------------------------