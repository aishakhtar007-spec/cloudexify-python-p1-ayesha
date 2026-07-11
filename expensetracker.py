# expense_tracker.py
# A simple command line app to keep track of my daily spending
# Author: [Your Name] | Reg No: CX-2026-XXXX

spending_list = []   # every expense will be stored here as a dictionary
serial_number = 1    # this goes up by 1 every time we add a new expense


def get_valid_amount():
    # keeps asking until the user types a proper positive number
    valid = False
    amount = 0
    while valid == False:
        user_input = input("How much did you spend (PKR)? ")
        try:
            amount = float(user_input)
            if amount <= 0:
                print("Amount should be greater than zero.")
            else:
                valid = True
        except ValueError:
            print("Please type numbers only, e.g. 250 or 99.50")
    return amount


def get_category_choice():
    category_list = ["Food", "Transport", "Shopping", "Bills", "Other"]
    print("Choose a category:")
    count = 1
    for c in category_list:
        print(str(count) + ". " + c)
        count += 1

    valid = False
    selected = ""
    while valid == False:
        user_input = input("Your choice (1-5): ")
        if user_input.isdigit() and 1 <= int(user_input) <= 5:
            selected = category_list[int(user_input) - 1]
            valid = True
        else:
            print("Enter a number between 1 and 5.")
    return selected


def add_expense():
    global serial_number
    print("\n== Add Expense ==")
    what = input("What was it for? ")
    amount = get_valid_amount()
    category = get_category_choice()

    record = {
        "sr": serial_number,
        "item": what,
        "amount": amount,
        "category": category
    }
    spending_list.append(record)
    print("Added! (entry #" + str(serial_number) + ")")
    serial_number = serial_number + 1


def view_expenses():
    print("\n== All Expenses ==")
    if len(spending_list) == 0:
        print("You haven't added anything yet.")
        return

    print("No.  Item                 Category      Amount")
    print("-" * 50)
    total_so_far = 0
    for record in spending_list:
        row = str(record["sr"]).ljust(5)
        row += record["item"].ljust(21)
        row += record["category"].ljust(14)
        row += "PKR " + format(record["amount"], ".2f")
        print(row)
        total_so_far = total_so_far + record["amount"]

    print("-" * 50)
    print("Total so far: PKR " + format(total_so_far, ".2f"))


def category_summary():
    print("\n== Summary By Category ==")
    if len(spending_list) == 0:
        print("Nothing to show yet.")
        return

    category_totals = {}
    overall_total = 0
    for record in spending_list:
        c = record["category"]
        overall_total = overall_total + record["amount"]
        if c not in category_totals:
            category_totals[c] = record["amount"]
        else:
            category_totals[c] = category_totals[c] + record["amount"]

    for c in category_totals:
        amt = category_totals[c]
        percent = amt / overall_total * 100
        print(c.ljust(12) + "PKR " + format(amt, ".2f") + "  (" + format(percent, ".1f") + "%)")


def filter_by_category():
    print("\n== Filter By Category ==")
    if len(spending_list) == 0:
        print("Nothing to filter, list is empty.")
        return

    wanted = input("Type the category you want to see: ").strip().lower()
    found_something = False
    filtered_total = 0

    print("No.  Item                 Amount")
    print("-" * 40)
    for record in spending_list:
        if record["category"].lower() == wanted:
            found_something = True
            row = str(record["sr"]).ljust(5)
            row += record["item"].ljust(21)
            row += "PKR " + format(record["amount"], ".2f")
            print(row)
            filtered_total = filtered_total + record["amount"]

    if found_something == False:
        print("No expenses found in that category.")
    else:
        print("-" * 40)
        print("Total: PKR " + format(filtered_total, ".2f"))


def delete_expense():
    print("\n== Delete Expense ==")
    if len(spending_list) == 0:
        print("Nothing to delete.")
        return

    view_expenses()
    user_input = input("\nType the No. of the expense to delete: ")

    if not user_input.isdigit():
        print("That's not a valid number.")
        return

    wanted_sr = int(user_input)
    position = -1
    for i in range(len(spending_list)):
        if spending_list[i]["sr"] == wanted_sr:
            position = i
            break

    if position == -1:
        print("Couldn't find an expense with that number.")
        return

    item_name = spending_list[position]["item"]
    answer = input("Delete '" + item_name + "'? Type yes or no: ").strip().lower()
    if answer == "yes":
        spending_list.pop(position)
        print("Deleted.")
    else:
        print("Okay, keeping it.")


def save_expenses():
    file = open("my_expenses.csv", "w")
    file.write("sr,item,amount,category\n")
    for record in spending_list:
        line = str(record["sr"]) + "," + record["item"] + "," + str(record["amount"]) + "," + record["category"]
        file.write(line + "\n")
    file.close()
    print("Saved to my_expenses.csv")


def load_expenses():
    global serial_number
    try:
        file = open("my_expenses.csv", "r")
    except FileNotFoundError:
        return  # nothing saved yet, that's okay for the first run

    lines = file.readlines()
    file.close()

    first_line = True
    for line in lines:
        if first_line:
            first_line = False  # skip the header row
            continue
        line = line.strip()
        if line == "":
            continue
        parts = line.split(",")
        record = {
            "sr": int(parts[0]),
            "item": parts[1],
            "amount": float(parts[2]),
            "category": parts[3]
        }
        spending_list.append(record)
        serial_number = record["sr"] + 1


def print_menu():
    print("\n*********************************")
    print("      PERSONAL EXPENSE TRACKER")
    print("*********************************")
    print("1 - Add expense")
    print("2 - View all expenses")
    print("3 - Category summary")
    print("4 - Filter by category")
    print("5 - Delete an expense")
    print("6 - Save now")
    print("7 - Save and quit")
    print("*********************************")


def main():
    print("Checking for saved expenses...")
    load_expenses()
    print("Loaded " + str(len(spending_list)) + " expense(s).")

    running = True
    while running == True:
        print_menu()
        option = input("Choose an option (1-7): ").strip()

        if option == "1":
            add_expense()
        elif option == "2":
            view_expenses()
        elif option == "3":
            category_summary()
        elif option == "4":
            filter_by_category()
        elif option == "5":
            delete_expense()
        elif option == "6":
            save_expenses()
        elif option == "7":
            save_expenses()
            print("Goodbye!")
            running = False
        else:
            print("Please choose a number from 1 to 7.")


main()
