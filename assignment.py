print("Please fill your details in caps")
print()
print()
print()

print("The Keywords Are CHECK_BALANCE, DEPOSIT AND WITHDRAW")

transactions = []
print()
print()
print()
class Bankaccount:

    def __init__(self, Accountname, Accountbalance, pin):
        self.Accountname = Accountname
        self.Accountbalance = Accountbalance  
        self.pin = pin

        
user = Bankaccount(str(input("Type your full name:")), 0, int(input("Create a pin:")))
print("Hello" + user.Accountname)

user_pin = user.pin 
print()

command_1 = input()
print()
if command_1 == "BALANCE":
    print()
    print("Your Current Account Balance:"); print(user.Accountbalance)

print()

command_2 = input()
if command_2 == "DEPOSIT":
    print()
    balance_1 = int(input("Type in the amount you want to deposit:"))
    if balance_1 >= 0:
        user.Accountbalance = balance_1
transactions.append("DEPOSIT:"); transactions.append(balance_1)

print("Your New Account Balance Is:")
print(int(user.Accountbalance))

print()

command_3 = input()
if command_3 == "WITHDRAW":
    print()
    amount = int(input("Input amount to be withdrawn:"))
    print()
    pin_1 = int(input("Input your pin:"))
    if pin_1 == user_pin and amount <= user.Accountbalance:
        new_balance = user.Accountbalance - amount
        print()
    user.Accountbalance = new_balance 
print("Your amount has been wIthdrawn")
print()
print("Your New Balance Is:"); print(user.Accountbalance)
transactions.append("WITHDRAWAL:"); transactions.append(amount)

transaction_history = str(input())
if transaction_history == "TRANSACTIONS":
    print()
    print(transactions)

#int cannot be converted to str
