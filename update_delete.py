from validation import validate_amount, validate_category, validate_description, validate_payment_mode


def update_delete():
    print("Update/Delete Module")
    print("-" * 50)
    search_id = input("Enter the ID of the expense to update/delete: ")
    file = open("expenses.txt","r")
    file_lines = file.readlines()
    file.close()

    found = False

    for i in range(len(file_lines)):
        line = file_lines[i]
        expense_id, amount, category, payment_mode, description = line.strip().split(",")

        if search_id == expense_id:
            found = True

            print("Expense Found:")
            print("-" * 50)
            print("ID :", expense_id)
            print("Amount :", amount)
            print("Category :", category)
            print("Payment Mode :", payment_mode)
            print("Description :", description)
            print("-" * 50)

            choice = input("Do you want to update/delete this expense? (update/delete): ")

            if choice.lower() == "update":
               while True:
                    new_amount = input("Enter new amount(or press Enter to keep current amount): ")
                    if new_amount == "":
                        new_amount = amount
                        break
                    elif validate_amount(new_amount):
                        break
                    else:
                        print("Invalid amount. Please enter a valid number.")
                
               while True:
                    new_category = input("Enter new category (Press Enter to keep current): ")

                    if new_category == "":
                        new_category = category
                        break

                    elif validate_category(new_category):
                        break

                    else:
                        print("Invalid Category! Please try again.")

               while True:
                    new_payment_mode = input("Enter new payment mode (Press Enter to keep current): ")

                    if new_payment_mode == "":
                        new_payment_mode = payment_mode
                        break

                    elif validate_payment_mode(new_payment_mode):
                        break

                    else:
                        print("Invalid Payment Mode! Please try again.")
               while True:
                    new_description = input("Enter new description (Press Enter to keep current): ")

                    if new_description == "":
                        new_description = description
                        break

                    elif validate_description(new_description):
                        break

                    else:
                        print("Invalid Description! Please try again.")
                 
               file_lines[i] = f"{expense_id},{new_amount},{new_category},{new_payment_mode},{new_description}\n"

               file = open("expenses.txt", "w")
               file.writelines(file_lines)
               file.close()

               print("Expense Updated Successfully.")

               break
            elif choice.lower() == "delete":
                confirm = input("Are you sure you want to delete this expense? (yes/no): ")
                if confirm.lower() == "yes":
                    del file_lines[i]
                    file = open("expenses.txt", "w")
                    file.writelines(file_lines)
                    file.close()
                    print("Expense Deleted Successfully.")
                else:
                    print("Deletion cancelled.")
                break
            
    if not found:
        print("Expense ID not found.")
