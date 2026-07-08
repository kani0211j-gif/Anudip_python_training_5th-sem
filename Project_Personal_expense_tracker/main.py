from add_expense import add_expense
from view_expense import view_expense
from search_expense import search_expense
from update_delete import update_delete
from reports import generate_report
 
def main():
    print("=" * 50)
    print("       PERSONAL EXPENSE TRACKER")
    print("       Track Your Daily Expenses!!!")
    print("=" * 50)
    
    while True:
        print("\nMain Menu")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Search Expenses")
        print("4. Update/Delete Expense")
        print("5. Generate Report")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ")
        if choice == '1':
            add_expense()
        elif choice == '2':
            view_expense()
        elif choice == '3':
            search_expense()
        elif choice == '4':
            update_delete()
        elif choice == '5':
            generate_report()
        elif choice == '6':
            print("=" * 50)
            print("Thank you for using the Personal Expense Tracker!")
            print("=" * 50)
            break
        else:
            print("Invalid choice. Please try again.")
if __name__ == "__main__":
    main()           
