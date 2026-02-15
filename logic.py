print("Hello! This is a simple ideal budget calculator. Enter the details so we can get started!")

expenses = []
income = 0
currency_symbol = input("Enter the currency symbol (cannot change after): ")

def menu():
    print()
    print("MENU!")
    print("1. Change income")
    print("2. Add an expense")
    print("3. See budget")
    print("4. Quit")
    u = int(input("What option would you like to proceed with? (1-4) "))
    return u

u = menu()

while u != 4:
    if u == 1:
        u1 = int(input("Enter 1 for main income or 2 for side incomes? "))
        main_i = 0
        side_i = 0
        
        if u1 == 1:
            main_i = float(input("Enter your main income: "))
            tax = float(input("Enter the % of tax you pay: "))
            main_i = main_i * ((100 - tax) / 100) 
        elif u1 == 2: 
            side_i = float(input("Enter your side income: "))
        else:
            break
        
        income = main_i + side_i
        print(f"Your total income is {income:.2f}{currency_symbol}")
    
    elif u == 2:
        name = input("Enter the type of expense (rent/food): ")
        amount = float(input(f"Enter the amount spent on {name}: "))
        expenses.append([name, amount])
        print(f"Added {name}: {amount}{currency_symbol}")
    
    elif u == 3:
        total_spent = sum(exp[1] for exp in expenses)
        balance = income - total_spent
        
        print("\n" + "="*50)
        print("YOUR BUDGET SUMMARY")
        print("="*50)
        print(f"Total Income:  {income:.2f}{currency_symbol}")
        print(f"Total Spent:   {total_spent:.2f}{currency_symbol}")
        print(f"BALANCE:       {balance:.2f}{currency_symbol}")
        
        if expenses:
            print("\nEXPENSES:")
            for i, exp in enumerate(expenses, 1):
                print(f"  {i}. {exp[0]:10}: {exp[1]:6.2f}{currency_symbol}")
        else:
            print("No expenses added yet!")
    
    u = menu()
    
print("All set! Good luck!")
