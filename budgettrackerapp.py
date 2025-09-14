
import json  # Import the JSON module for saving/loading data

def add_expense(expenses, description, amount):
    """
    Add a new expense to the expenses list.
    Args:
        expenses (list): List of expense dictionaries.
        description (str): Description of the expense.
        amount (float): Amount spent.
    """
    expenses.append({"description": description, "amount": amount})
    print(f"Added expense: {description}, Amount: {amount}")

def get_total_expenses(expenses):
    """
    Calculate the total amount spent from all expenses.
    Args:
        expenses (list): List of expense dictionaries.
    Returns:
        float: Total expenses amount.
    """
    return sum(expense['amount'] for expense in expenses)

def get_balance(budget, expenses):
    """
    Calculate the remaining budget after expenses.
    Args:
        budget (float): Initial budget.
        expenses (list): List of expense dictionaries.
    Returns:
        float: Remaining budget.
    """
    return budget - get_total_expenses(expenses)

def show_budget_details(budget, expenses):
    """
    Display the budget, all expenses, total spent, and remaining budget.
    Args:
        budget (float): Initial budget.
        expenses (list): List of expense dictionaries.
    """
    print(f"Total Budget: {budget}")
    print("Expenses:")
    for expense in expenses:
        print(f"- {expense['description']}: {expense['amount']}")
    print(f"Total Spent: {get_total_expenses(expenses)}")
    print(f"Remaining Budget: {get_balance(budget, expenses)}")

def load_budget_data(filepath):
    """
    Load budget and expenses data from a JSON file.
    Args:
        filepath (str): Path to the JSON file.
    Returns:
        tuple: (initial_budget, expenses)
    """
    try:
        with open(filepath, 'r') as file:
            data = json.load(file)
            return data['initial_budget'], data['expenses']
    except (FileNotFoundError, json.JSONDecodeError):
        # Return default values if the file doesn't exist or is empty/corrupted
        return 0, []
def save_budget_data(filepath, initial_budget, expenses):
    """
    Save budget and expenses data to a JSON file.
    Args:
        filepath (str): Path to the JSON file.
        initial_budget (float): Initial budget value.
        expenses (list): List of expense dictionaries.
    """
    data = {
        'initial_budget': initial_budget,
        'expenses': expenses
    }
    with open(filepath, 'w') as file:
        json.dump(data, file, indent=4)


def main():
    """
    Main function to run the Budget Tracker App.
    Handles user input and menu navigation.
    """
    print("Welcome to the Budget App")  # Greet the user

    # Ask user for their initial budget
    initial_budget = float(input("Please enter your initial budget: "))

    # Uncomment below to use file-based persistence
    # filepath = 'budget_data.json'  # Path to save/load data
    # initial_budget, expenses = load_budget_data(filepath)

    budget = initial_budget  # Store the initial budget
    expenses = []  # Initialize an empty list for expenses

    # Main loop for user interaction
    while True:
        print("\nWhat would you like to do?")
        print("1. Add an expense")
        print("2. Show budget details")
        print("3. Exit")
        choice = input("Enter your choice (1/2/3): ")

        if choice == "1":
            # Add a new expense
            description = input("Enter expense description: ")
            amount = float(input("Enter expense amount: "))
            add_expense(expenses, description, amount)
        elif choice == "2":
            # Show current budget and expenses
            show_budget_details(budget, expenses)
        elif choice == "3":
            # Exit the app
            print("Exiting Budget App. Goodbye!")
            break
        else:
            # Handle invalid menu choices
            print("Invalid choice, please choose again.")

# Entry point for the script
if __name__ == "__main__":
    main()