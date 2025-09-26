import matplotlib.pyplot as plt

for code in range(50000):
    for block in range(3):
        print("WELCOME TO YOUR EXPENSE TRACKER")
        print("1. FOOD")
        print("2. TRANSPORT")
        print("3. DATA")
        

        expenses = ["Food", "Transport", "Data"]
        print()

        command = int(input("CHOOSE WHICH EXPENSE YOU WANT TO RECORD: "))
    

        if command == 1:
            value1 = int(input("ENTER THE VALUE OF YOUR EXPENSE: "))
            print()
            
            
        elif command == 2:
            value2 = int(input("ENTER THE VALUE OF YOUR EXPENSE: "))
            print()
            
            
        elif command == 3:
            value3 = int(input("ENTER THE VALUE OF YOUR EXPENSE: "))
            print()
            
    print()
    print()
    expense_values = [value1, value2, value3]
    print("HERE IS A CHART OF YOUR EXPENSES")
    print()
    plt.bar(expenses, expense_values)
    plt.title("EXPENSE TRACKER")
    plt.xlabel("CATEGORIES")
    plt.ylabel("EXPENSES")
    plt.show()
        