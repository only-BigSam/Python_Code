import matplotlib.pyplot as plt
import numpy as np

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
        

    expense_values = [value1, value2, value3]
    print("YOUR GIVEN DATA WILL BE DISPLAYED IN A CHART")
    print()
    print("1. BAR CHART")
    print("2. PIE CHART")
    print("3. HISTOGRAM")
    print()
    chart = int(input("CHOOSE WHICH CHART U WOULD LIKE FOR US TO DISPLAY: "))

    if chart == 1:
        print("HERE IS A CHART OF YOUR EXPENSES")
        print()
        plt.bar(expenses, expense_values)
        plt.title("EXPENSE TRACKER")
        plt.xlabel("CATEGORIES")
        plt.ylabel("EXPENSES")
        plt.show()   
        print()
    
    elif chart == 2: 
        colours = ["Green", "Red", "Yellow"]
        y = np.array(expense_values)
        mylabels = expenses

        plt.pie(y, labels = mylabels, shadow = True, colors = colours)
        plt.show() 


    elif chart == 3:
        y = np.random.normal(expense_values)
        mylabel = expenses

        plt.hist(y)
        plt.show()
