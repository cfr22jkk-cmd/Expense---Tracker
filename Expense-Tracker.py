import csv
import datetime
import os
from datetime import date
os.system('cls' if os.name == 'nt' else 'clear')

FILE = 'C:\\Users\\TUF\\Desktop\\Coding Shit\\Python\\Expense-Tracker\\expenses.csv'
Budget = 100

def load_expense():
    expenses = []

    if not os.path.exists(FILE):
        return []

    with open(FILE, 'r', newline='') as f:
        reader = csv.DictReader(f)
        for row in reader:
            row['amount'] = float(row['amount'])
            expenses.append(row)

    return expenses


def save_expense(expenses):
    with open(FILE, 'w', newline='') as f:
        fieldnames = ['name', 'category', 'amount', 'date']
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(expenses)
        

def add_expense(expenses):
    print('\n======== Add Expense ========')
    name = input('Enter expense name (q to quit): ').strip()
    if name.lower() == 'q':
        return '\n'
    
    while True:
        try:
            amount = float(input('Enter amount: $'))
            if amount > 0:
                break
            print('Amount must be bigger than Zero!')
        except ValueError:
            print('Enter a Valid number like 12.50')

    try:
        category = input('Enter category (food, utilites, etc.): ').strip()
        if category.isdigit():
            print('Category cannot be a Number!')
            category = 'other'

        if category == '':
            category = 'other'
    except ValueError:
        print('Enter category (food, utilites, etc.)')

    date = datetime.date.today()

    expense = {
        'name': name,
        'amount': amount,
        'category': category,
        'date': date,
    }
    expenses.append(expense)
    save_expense(expenses)
    print('Expense Added Successfully!\n')


def show_expenses(expenses, Budget):
    if len(expenses) == 0:
        print('No Expenses to show!\n')
        return

    print()
    print('Expense         Amount     Category     Date')
    print('-----------------------------------------------')

    total = 0
    for i, expense in enumerate(expenses, start=1):
        total += expense['amount']
        print(i,'.',f'{expense['name']:8}','   $',round(expense['amount'], 2),'      ',expense['category'],' ',expense['date'])

    Budget -= total
    print('-----------------------------------------------')
    print(f'Total: ${total:.2f}')
    print(f'Budget: ${Budget:.2f}\n')


def show_totals(expenses):
    if len(expenses) == 0:
        return

    total = 0
    total_category = {}

    for expense in expenses:
        total += expense['amount']

        category = expense['category']
        if category in total_category:
            total_category[category] += expense['amount']
        else:
            total_category[category] = expense['amount']

    print(f'Total Spent: ${total:.2f}\n')
    print('By Category:')
    for category, amount in total_category.items():
        print(f'{category} : ${amount:.2f}')
    

def del_expense(expenses):
    if len(expenses) == 0:
        print('No Expenses to Delete!\n')
        return 

    show_expenses(expenses)
    print()

    while True:
        choice = input('Enter task number (q to quit): ')
        if choice.lower() == 'q':
            return '\n'

        try:
            choice = int(choice)
            choice -= 1
            if 0 <= choice < len(expenses):
                removed = expenses[choice]
                del expenses[choice]
                save_expense(expenses)
                print(f'Expesnse {removed['name']} ${removed['amount']} Deleted!\n')
                break
        except ValueError:
            print('Number out of range!')


def main():
    expenses = load_expense()

    while True:
        print('======== Expense Tracker ========')
        print('1. Add Expense')
        print('2. Show Expenses')
        print('3. Show Totals')
        print('4. Delete Expense')
        print('5. Exit Program')

        choice = int(input('Enter Choice (1-5): '))

        if choice == 1:
            add_expense(expenses)
        elif choice == 2:
            show_expenses(expenses, Budget)
        elif choice == 3:
            show_totals(expenses)
        elif choice == 4:
            del_expense(expenses)
        elif choice == 5:
            print('Goodbye...')
            break
        else:
            print('Invalid Input!')

if __name__ == '__main__':
    main()
