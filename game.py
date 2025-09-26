#Simple game using random module(1-12)
#Addition
#multiplication
#Subtraction
#New game
#Old game
# Main menu,
# #running infinitely, high score, 10 questions each, using file and error handling, email saved per user

import re
import random
import json


def addition():
    for block1 in range(1):
        number1 = random.randint(1,12)
        number2 = random.randint(1,12)
        print(number1, end=" ")
        print("+", end=" ")
        print(number2, end=": ")
        user_answer1 = int(input())
        correct_answer1 = number1 + number2
        with open("user_addition.json", "w") as addition_answers:
            json.dump(correct_answer1, addition_answers)
        print()
        return number1,number2
        

def subtraction():
    for block2 in range(1):
        number3 = random.randint(1,12)
        number4 = random.randint(1,12)
        print(number3, end=" ")
        print("-", end=" ")
        print(number4, end=": ")
        user_answer1 = int(input())
        correct_answer2 = number3 - number4
        with open("user_subtraction.json", "w") as subtraction_answers:
            json.dump(correct_answer2, subtraction_answers)
        print()
        return number3,number4
        
def multiplication():
    for block3 in range(1):
        number5 = random.randint(1,10)
        number6 = random.randint(1,10)
        print(number5, end=" ")
        print("*", end=" ")
        print(number6, end=": ")
        user_answer1 = int(input())        
        correct_answer3 = number5 * number6
        with open("user_multiplication.json", "w") as multiplication_answers:
            json.dump(correct_answer3, multiplication_answers)        
        print()
        return number5,number6
        

def options():
    print("1. ADDITION")
    print("2. SUBTRACTION")
    print("3. MULTIPLICATION")
    return

def valid_email(email):
    pattern = "^\D+\w+@\D+$"
    if re.match(pattern, email):
      return "Your Email Is Valid......Confirming It Is U"
    else:
        return "Invalid Email.......Try Again" 
    

def main_menu():
    print("YOUR MAIL SHOULD BE IN THE FORMAT (namename01@gmail.com)")
    with open("new_game.json", "w") as file:
        mail = json.dump(input("Enter Your Mail: "), file)
    print()
    return mail

addition_answers = []
subtraction_answers = []
multiplication_answers = []
addition_answers2 = []
subtraction_answers2 = []
multiplication_answers2 = []


for code in range(40):
    print("1.NEW GAME")
    print("2.OLD GAME")
    print()
    game = int(input("Select which one u want to play: "))
    print()

    if game == 1:
        print("YOUR MAIL SHOULD BE IN THE FORMAT (namename01@gmail.com)")
        with open("new_game.json", "w") as file:
            mail = json.dump(input("Enter Your Mail: "), file)
            is_valid = valid_email("email")
            print(f'{mail} Is Valid: {is_valid}')
            print()
        if mail != True:
            main_menu('menu')


        print()
        


        options("option")
        print()
        choice1 = int(input("WHICH WOULD U LIKE TO PLAY? "))
        
        if choice1 == 1:
            for add in range(10):
                a,b = addition(1)  # Assigns a to number 1 and b to number 2
                addition_answers.append(a + b)
        elif choice1 == 2:
            for sub in range(1):
                c,d = subtraction(1)
                subtraction_answers.append(c - d)
        elif choice1 == 3:
            for mul in range(1):
                e,f = multiplication(1)
                multiplication_answers.append(e * f)

        print("Your answers are: ", end="")
        with open("user_addition.json", "r") as file:
            data = json.load(file)
            print(data,",", end="")
        with open("user_subtraction.json", "r") as file:
            data = json.load(file)
            print(data,",", end="")
        with open("user_multiplication.json", "r") as file:
            data = json.load(file)
            print(data,",")
        print()
    

        print("Then The Correct Answers Are,....... ", end="")
        print('For Addition: ', end="")
        print(addition_answers)
        print('For Subtraction: ', end="")
        print(subtraction_answers)
        print('For Multiplication: ', end="")
        print(multiplication_answers)


        
        

    elif game == 2:
        print("YOUR MAIL SHOULD BE IN THE FORMAT (namename01@gmail.com)")
        with open("old_game.json", "w") as file:
            mail = json.dump(input("Enter Your Mail: "), file)
            is_valid = valid_email("email")
            print(f'{mail} Is Valid: {is_valid}')
            print()
        if mail != True:
            main_menu('menu')

        with open("new_game.json", "r") as file:
            data = json.load(file)
        if mail == data:
            print("Signing U In.....")
        else:
            print("Wrong Email,...Try Again")
            main_menu('mail')



        options("option")
        print()
        choice2 = int(input("WHICH WOULD U LIKE TO PLAY? "))
        if choice2 == 1:
            for add in range(10):
                a,b = addition(1)  # Assigns a to number 1 and b to number 2
                addition_answers2.append(a + b)
        elif choice1 == 2:
            for sub in range(1):
                c,d = subtraction(1)
                subtraction_answers2.append(c - d)
        elif choice1 == 3:
            for mul in range(1):
                e,f = multiplication(1)
                multiplication_answers2.append(e * f)

        print()

        print("Your answers are: ", end="")
        with open("user_addition.json", "r") as file:
            data = json.load(file)
            print(data,",", end="")
        with open("user_subtraction.json", "r") as file:
            data = json.load(file)
            print(data,",", end="")
        with open("user_multiplication.json", "r") as file:
            data = json.load(file)
            print(data,",")
        print()
    

        print("Then The Correct Answers Are,....... ", end="")
        print('For Addition: ', end="")
        print(addition_answers2)
        print('For Subtraction: ', end="")
        print(subtraction_answers2)
        print('For Multiplication: ', end="")
        print(multiplication_answers2)




#Show me the regex and how to use it
#sending out a variable from my function