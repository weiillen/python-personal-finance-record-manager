#!/usr/bin/env python
# coding: utf-8

# In[ ]:


# Import the sys module for system-related functions
import sys

# Define a class 'Record' to represent a financial record
class Record:
    """Represent a record."""
    def __init__(self, category, description, amount):
        # Initialize attributes from parameters
        self._category = category
        self._description = description
        self._amount = amount

    @property
    def category(self):
        return self._category

    @property
    def description(self):
        return self._description

    @property
    def amount(self):
        return self._amount

# Define a class 'Records' to maintain a list of financial records and the initial amount of money
class Records:
    """Maintain a list of all the 'Record's and the initial amount of money."""
    def __init__(self):
        # Initialize attributes from the file or user input
        try:
            with open('records.txt', 'r') as file:
                self._initial_money = float(file.readline().strip())
                # Read and parse transaction records from the file
                transaction_records = [line.strip().split(',') for line in file.readlines()]
                # Ensure each sublist has at least one element before accessing indices
                transaction_records = [(item[0], item[1], float(item[2])) if len(item) >= 3 else (item[0], '', 0.0) for item in transaction_records]
                # Create 'Record' objects from the parsed records
                self._records = [Record(*item) for item in transaction_records]

        except FileNotFoundError:
            print("Invalid format in records.txt. Deleting the contents.")
            self._initial_money = self._get_initial_balance()
            self._records = []

        except Exception as e:
            sys.stderr.write(f"Error: {e}\n")
            sys.exit(1)

    def _get_initial_balance(self):
        # Prompt the user to input the initial balance
        while True:
            try:
                initial_balance = float(input("How much money do you have? "))
                return initial_balance
            except ValueError:
                print("Invalid value for money. Set to 0 by default.")

    # Method to add a new financial record
    def add(self, record_str, categories):
        records_data = [item.strip().split() for item in record_str.split(',')]
        for data in records_data:
            category, description, amount = data
            amount = float(amount)
            if categories.is_category_valid(category):
                record = Record(category, description, amount)
                self._records.append(record)
                print("Transaction added successfully.")
            else:
                print("Invalid category. Fail to add a record.")

    # Method to view financial records
    def view(self, filtered_records=None):
        # Display header for the records table
        print("Category        Description          Amount")
        print("=============== ==================== ======")
        # Choose records to display based on the filter
        records_to_display = filtered_records if filtered_records is not None else self._records
        # Display each record in a tabular format
        for index, record in enumerate(records_to_display, start=1):
            print(f"{index:<2} {record.category.ljust(15)} {record.description.ljust(20)} {record.amount:.2f}")
        print("===========================================")
        # Display the total amount of money
        total_amount = sum(record.amount for record in records_to_display)
        print(f"Now you have {total_amount + self._initial_money:.2f} dollars.")

    # Method to delete a financial record
    def delete(self, index_to_delete):
        try:
            index_to_delete = int(index_to_delete) - 1
            if 0 <= index_to_delete < len(self._records):
                # Remove the specified record and display a success message
                deleted_amount = self._records.pop(index_to_delete).amount
                print(f"Transaction deleted successfully. {deleted_amount} added back to the balance.")
            else:
                print("Invalid index. Fail to delete a record.")
        except ValueError:
            print("Invalid input. Fail to delete a record.")

    # Method to find records under a specified category
    def find(self, subcategories):
        # Filter records based on the specified subcategories
        filtered_records = list(filter(lambda record: record.category in subcategories, self._records))
        # Display the filtered records
        print("Here's your expense and income records under the specified category:")
        self.view(filtered_records)
        # Display the total amount under the specified category
        total_amount = sum(record.amount for record in filtered_records)
        print(f"The total amount above is {total_amount:.2f}.")

    # Method to save records to a file
    def save(self):
        try:
            with open('records.txt', 'w') as file:
                # Write the initial balance to the file
                file.write(f"{self._initial_money}\n")
                # Write each record to the file
                transaction_lines = [f"{record.category},{record.description},{record.amount}\n" for record in self._records]
                file.writelines(transaction_lines)
            print("Data saved to 'records.txt'. Exiting...")
        except Exception as e:
            sys.stderr.write(f"Error: {e}\n")

    # Method to close the file explicitly (not needed due to the 'with' statement)
    def close_file(self):
        pass  # The 'with' statement takes care of closing the file

# Define a class 'Categories' to maintain the category list and provide some methods
class Categories:
    """Maintain the category list and provide some methods."""
    def __init__(self):
        # Initialize categories as a nested list
        self._categories = ['expense', ['food', ['meal', 'snack', 'drink'], 'transportation', ['bus', 'railway']], 'income', ['salary', 'bonus']]

    # Method to view categories with indentation
    def view(self, categories=None, level=0):
        if categories is None:
            categories = self._categories
        if isinstance(categories, list):
            for item in categories:
                if isinstance(item, list):
                    self.view(item, level + 1)
                else:
                    print("  " * level + str(item))

    # Method to check if a category is valid
    def is_category_valid(self, category, categories=None):
        if categories is None:
            categories = self._categories
        if isinstance(categories, list):
            for item in categories:
                if isinstance(item, list):
                    if self.is_category_valid(category, item):
                        return True
                else:
                    if category == item:
                        return True
        return False

    # Method to find subcategories under a specified category
    def find_subcategories(self, category, categories):
        def find_subcategories_gen(category, categories, found=False):
            if type(categories) == list:
                for index, child in enumerate(categories):
                    yield from find_subcategories_gen(category, child, found)
                    if child == category and index + 1 < len(categories) \
                    and type(categories[index + 1]) == list:
                        yield from find_subcategories_gen(category, categories[index + 1], found=True)
            else:
                if categories == category or found == True:
                    yield categories
                
        return list(find_subcategories_gen(category, categories, found=False))

# Instantiate objects
categories = Categories()
records = Records()

# Main program loop
while True:
    # Prompt the user for a command
    command = input('\nWhat do you want to do (add / view / delete / view categories / find / exit)? ')
    # Process the user's command
    if command == 'add':
        # Prompt the user to input a new financial record
        record = input('Add some expense or income records with category, description, and amount (separate by spaces):\ncat1 desc1 amt1, cat2 desc2 amt2, cat3 desc3 amt3, ...\n')
        records.add(record, categories)
    elif command == 'view':
        # Display all financial records
        records.view()
    elif command == 'delete':
        # Prompt the user to input the index of the record to delete
        delete_record = input("Which record do you want to delete? ")
        records.delete(delete_record)
    elif command == 'view categories':
        # Display all categories
        categories.view()
    elif command == 'find':
        # Prompt the user to input a category to find
        category = input('Which category do you want to find? ')
        # Find subcategories under the specified category and display related records
        target_categories = categories.find_subcategories(category, categories._categories)
        records.find(target_categories)
    elif command == 'exit':
        # Save records to a file and exit the program
        records.save()
        records.close_file()  # Close the file explicitly before exiting
        break
    else:
        # Display an error message for an invalid command
        sys.stderr.write('Invalid command. Try again.\n')


# In[ ]:




