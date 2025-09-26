import json
def main():
    print("..........WELOME TO YOUR EXPENSE TRACKER..........")
    print()
    print()
    print("""          1.....Add Task
          2.....Edit Expense
          3.....Delete Expense
          4.....View All Expenses
          5.....View Expense Summary""")
    print()
    for code in range(6):
        try:
            opt = int(input("....Select Which Activity You Would Like To Do...."))
        except ValueError:
            print("Choose One Of The Options")

        else:
            break
    print()
    print()
    if opt == 1:
        add()
    # elif opt == 2:
    #     # edit()
    elif opt == 3:
        delete()
    elif opt == 4:
        view_all()
    elif opt ==5:
        summary()
    else:
        print("....Select A Given Option....")
    


def add():
    expense = int(input("....Enter How much You Spent....: "))
    item = str(input("....Enter The Item Or Service Purchased....: "))
    
    with open('expenses.json', "w") as file:
        json.dump({"expenses": expense, "items":item}, file)
    print("....Your Expense Has Been Added!....")

    back = input("....Back To Main Menu: Y/N....")
    if back == "Y" or "y":
        main()
    elif back == "N" or "n":
        exit()

def view_all():
    with open('expenses.json', "r") as file:
        data = json.load(file)
        print(data)


def delete():
    pass

# def edit():
#     with open('expenses.json', "r") as file:
#         data = json.load(file)
#         print(data)
#         opt = input("Choose Which Expense Ypu Want To Edit")
#         if opt == 1:
#             with open('expenses.json', 'w') as file:
#                 data = ()
#                 json.dump()

def summary():
    with open('expenses.json', 'r') as file:
        data = json.load(file)
        print(".....Here Is A Summary Of All Your Expenses.....")
        print()
        print(data)


main()