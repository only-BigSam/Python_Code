#Exceptions are errors that occur durint the execution of your code
#Keywords to handling errors:
#Try/except, finally/else
#Try cannot exist without except

#   try:
#       code that may run an error
#   except ErrorName(optional):
#       code to run if theres an error




#zero division error:when youre dividing by 0

#multiple excepts can go with one try
#Value error is when were given when were given a value we can process
#Type error
#IndexError
#KeyError
#FileNotFound
#ImportError



#try/except
try:
    num1 =  int(input("Enter the first number"))
    num2 = int(input("Enter the second number"))

    res = num1 / num2

    print(res)

except ZeroDivisionError:
    print("Your num 2 cannot be zero(0)")
    result = 0
    print(result)

except ValueError:
    print("The numer has to be an integer")
    result = 0
    print(result)

except:
    print("Restart the program")

## finally/else
#finally will execute whether there is an error or not
#else works only when theres no error
    

#                                                           TASK
##Install third party module pequests an pip install requests

#matplotlib

#expense tracker with barchart summary
#Tracking user expense per category
#Summarise expensesper category
