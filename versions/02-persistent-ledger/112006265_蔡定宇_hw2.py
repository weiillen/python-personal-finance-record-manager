#!/usr/bin/env python
# coding: utf-8

# In[ ]:


import sys

# Function to get initial balance from user input
def get_initial_balance():
    while True:
        try:
            initial_balance = float(input("How much money do you have? "))
            return initial_balance
        except ValueError:
            print("Invalid value for money. Set to 0 by default.")

# Function to handle adding a new transaction
def add_transaction(records):
    while True:
        try:
            transaction_data = input("Add some expense or income records with description and amount: ")
            description, amount = transaction_data.split()
            amount = float(amount)
            records.append((description, amount))
            print("Transaction added successfully.")
            return amount
        except ValueError:
            print("Invalid value for money. Fail to add a record.")

# Function to handle deleting a transaction
def delete_transaction(records):
    while True:
        try:
            print("Here's your expense and income records:")
            print_records(records)
            index_to_delete = int(input("Which record do you want to delete? ")) - 1
            if 0 <= index_to_delete < len(records):
                deleted_amount = records.pop(index_to_delete)[1]
                print(f"Transaction deleted successfully. {deleted_amount} added back to the balance.")
                return deleted_amount
            else:
                print("Invalid index. Fail to delete a record.")
        except ValueError:
            print("Invalid input. Fail to delete a record.")

# Function to print transaction records
def print_records(records):
    print("Index Description          Amount")
    print("===== ==================== ======")
    for idx, (description, amount) in enumerate(records, start=1):
        print(f"{idx:5} {description.ljust(20)} {amount:.2f}")
    print("=================================")

# Function to save data to 'records.txt' before exiting
def save_data(initial_balance, records):
    try:
        with open('records.txt', 'w') as file:
            file.write(f"{initial_balance}\n")
            for transaction in records:
                file.write(f"{transaction[0]},{transaction[1]}\n")
        print("Data saved to 'records.txt'. Exiting...")
    except Exception as e:
        sys.stderr.write(f"Error: {e}\n")

# Main function to control the program flow
def main():
    try:
        # Try opening 'records.txt' and reading data
        with open('records.txt', 'r') as file:
            initial_balance = float(file.readline().strip())
            transaction_records = [line.strip().split(',') for line in file.readlines()]
            transaction_records = [(item[0], float(item[1])) for item in transaction_records]
    except FileNotFoundError:
        print("Invalid format in records.txt. Deleting the contents.")
        initial_balance = get_initial_balance()
        transaction_records = []
    except Exception as e:
        sys.stderr.write(f"Error: {e}\n")
        sys.exit(1)

    new_balance = initial_balance  # Initialize new_balance with initial_balance

    # Main while loop to handle commands
    while True:
        # Prompt user for command
        command = input("Enter command (add/view/delete/exit): ").lower()

        # Add a new transaction
        if command == "add":
            amount = add_transaction(transaction_records)
            new_balance += amount

        # Delete a transaction
        elif command == "delete":
            deleted_amount = delete_transaction(transaction_records)
            new_balance -= deleted_amount

        # View transaction records and final balance
        elif command == "view":
            print("Here's your expense and income records:")
            print_records(transaction_records)
            print(f"Now you have {new_balance:.2f} dollars.")

        # Exit the program and save data to 'records.txt' before exiting
        elif command == "exit":
            save_data(initial_balance, transaction_records)
            break

        # Invalid command
        else:
            print("Invalid command. Please try again.")

# Run the main function if this script is executed
if __name__ == "__main__":
    main()


# In[ ]:





# In[ ]:




