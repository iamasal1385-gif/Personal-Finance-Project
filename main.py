from finance_manager import FinanceManager

manager = FinanceManager()

while True:

    print("\n==============================")
    print(" Personal Finance Manager ")
    print("==============================")

    print("1. Add Income")
    print("2. Add Expense")
    print("3. Show Transactions")
    print("4. Search Transaction")
    print("5. Edit Transaction")
    print("6. Delete Transaction")
    print("7. Show Balance")
    print("8. Save Data")
    print("9. Exit")

    choice = input("Choose an option: ")

    if choice == "1":

        try:
            id = input("ID: ")
            title = input("Title: ")
            amount = float(input("Amount: "))
            category = input("Category: ")
            date = input("Date: ")

            manager.add_income(id, title, amount, category, date)

        except ValueError:
            print("Invalid amount!")

    elif choice == "2":

        try:
            id = input("ID: ")
            title = input("Title: ")
            amount = float(input("Amount: "))
            category = input("Category: ")
            date = input("Date: ")

            manager.add_expense(id, title, amount, category, date)

        except ValueError:
            print("Invalid amount!")

    elif choice == "3":

        manager.show_transactions()

    elif choice == "4":

        keyword = input("Search: ")
        manager.search_transaction(keyword)

    elif choice == "5":

        id = input("Transaction ID: ")
        manager.edit_transaction(id)

    elif choice == "6":

        id = input("Transaction ID: ")
        manager.delete_transaction(id)

    elif choice == "7":

        manager.calculate_balance()

    elif choice == "8":

        manager.save()
        print("Data saved successfully.")

    elif choice == "9":

        manager.save()
        print("Goodbye!")
        break

    else:

        print("Invalid option.")