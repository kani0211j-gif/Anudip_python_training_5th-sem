#to update or delete the expenses from the expenses.txt file based on the ID entered by the user
from validation import validate_amount, validate_category, validate_description, validate_payment_mode
#--------------------------------------------------------------------------------
def update_delete():
    print("Update/Delete Module")
    print("-" * 50)
#to get the ID of the expense to update or delete from the user
    search_id = input("Enter the ID of the expense to update/delete: ")
#----------------------------------------------------------------------------------
#to read the expenses from the expenses.txt file and display the matching expense to the user
    file = open("expenses.txt","r")
    file_lines = file.readlines()
    file.close()

    found = False
# for loop to iterate through the expenses and find the matching expense based on the ID entered by the user
    for i in range(len(file_lines)):
        line = file_lines[i]

        expense_id, amount, category, payment_mode, description = line.strip().split(",")
#to check if the ID entered by the user matches the ID of the expense in the expenses.txt file
        if search_id == expense_id:
            found = True
#to get the details of the matching expense and display them to the user
            print("Expense Found:")
            print("-" * 50)
            print("ID :", expense_id)
            print("Amount :", amount)
            print("Category :", category)
            print("Payment Mode :", payment_mode)
            print("Description :", description)
            print("-" * 50)
#to get the choice from the user to update or delete the matching expense
            choice = input("Do you want to update/delete this expense? (update/delete): ")
#to check if the user wants to update the matching expense
            if choice.lower() == "update":
               
               while True:
# to get the new amount from the user to update the matching expense
                    new_amount = input("Enter new amount(or press Enter to keep current amount): ")
                    if new_amount == "":
                        new_amount = amount
                        break
                    elif validate_amount(new_amount):
                        break
                    else:
                        print("Invalid amount. Please enter a valid number.")
#-------------------------------------------------------------------------------------  
# to get the new category from the user to update the matching expense              
               while True:
                    new_category = input("Enter new category (Press Enter to keep current): ")

                    if new_category == "":
                        new_category = category
                        break

                    elif validate_category(new_category):
                        break

                    else:
                        print("Invalid Category! Please try again.")
#--------------------------------------------------------------------------------------
# to get the new payment mode from the user to update the matching expense
               while True:
                    new_payment_mode = input("Enter new payment mode (Press Enter to keep current): ")

                    if new_payment_mode == "":
                        new_payment_mode = payment_mode
                        break

                    elif validate_payment_mode(new_payment_mode):
                        break

                    else:
                        print("Invalid Payment Mode! Please try again.")
#-----------------------------------------------------------------------------------------
# to get the new description from the user to update the matching expense
               while True:
                    new_description = input("Enter new description (Press Enter to keep current): ")

                    if new_description == "":
                        new_description = description
                        break

                    elif validate_description(new_description):
                        break

                    else:
                        print("Invalid Description! Please try again.")
#-----------------------------------------------------------------------------------------
# to update the matching expense in the expenses.txt file with the new details entered by the user
               file_lines[i] = f"{expense_id},{new_amount},{new_category},{new_payment_mode},{new_description}\n"
#-----------------------------------------------------------------------------------------------------------
# to write the updated expenses to the expenses.txt file
               file = open("expenses.txt", "w")
               file.writelines(file_lines)
               file.close()

               print("Expense Updated Successfully.")

               break
#------------------------------------------------------------------------------------------------------
            elif choice.lower() == "delete":
# to confirm the deletion of the matching expense from the expenses.txt file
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
#----------------------------------------------------------------------------------------------------------
