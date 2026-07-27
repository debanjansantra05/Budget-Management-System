print("Welcome To LPAI Expense Tracker")

office = 0.0
maintenance = 0.0
utilities = 0.0
travel = 0.0
miscellaneous = 0.0

while True:
    print("\nChoose an option")
    print("1. Add Expense")
    print("2. Show Summary")
    print("3. Export Data")
    print("4. Remove Expense")
    print("5. Exit")

    choice = input("\nEnter your choice: ")

    match choice:

        case "1":
            print("\nCategories: Office, Maintenance, Utilities, Travel, Miscellaneous")

            category = input("Enter Category: ").lower()
            amount = float(input("Enter Amount: "))

            if category == "office":
                office += amount
            elif category == "maintenance":
                maintenance += amount
            elif category == "utilities":
                utilities += amount
            elif category == "travel":
                travel += amount
            elif category == "miscellaneous":
                miscellaneous += amount
            else:
                print("Invalid Category!")

            print(f"Added ${amount} to {category} category.")

        case "2":
            total = office + maintenance + utilities + travel + miscellaneous

            print("\nExpense Summary")
            print(f"Office: ${office}")
            print(f"Maintenance: ${maintenance}")
            print(f"Utilities: ${utilities}")
            print(f"Travel: ${travel}")
            print(f"Miscellaneous: ${miscellaneous}")
            print(f"Total Expense: ${total}")

            if total > 500:
                print("Warning! Budget utilization exceeds $500.")
            elif total == 0:
                print("No expenses recorded.")
            else:
                print("Expenses are within the budget.")

        case "3":
            file = open("expenses.txt", "w")
            file.write(str(office) + "\n")
            file.write(str(maintenance) + "\n")
            file.write(str(utilities) + "\n")
            file.write(str(travel) + "\n")
            file.write(str(miscellaneous) + "\n")
            file.close()

            print("Data exported successfully.")

        case "4":
            print("\nCategories: Office, Maintenance, Utilities, Travel, Miscellaneous")

            category = input("Enter Category: ").lower()
            amount = float(input("Enter Amount to Remove: "))

            if category == "office":
                office -= amount
            elif category == "maintenance":
                maintenance -= amount
            elif category == "utilities":
                utilities -= amount
            elif category == "travel":
                travel -= amount
            elif category == "miscellaneous":
                miscellaneous -= amount
            else:
                print("Invalid Category!")

            print(f"Removed ${amount} from {category} category.")

        case "5":
            print("Exit...")
            break

        case _:
            print("Invalid input")