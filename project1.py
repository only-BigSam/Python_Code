for quiz in range(3):

    print("1.ADDITION")
    print("2.SUBTRACTION")
    print("3.MULTIPLICATION")


    print()
    print()


    command = input("CHOOSE ONE OF THE THREE: ")

    if command == "1":
        correct_answers1 = []
        user_answers1 = []
        for addition in range(2):
            import random
            number1 = random.randint(1,100)
            number2 = random.randint(1,100)
            print(number1, end=" ")
            print("+", end=" ")
            print(number2, end=": ")
            user_answer1 = int(input())

            correct_answer1 = number1 + number2
            correct_answers1.append(correct_answer1)
            user_answers1.append(user_answer1)


        print("YOUR ANSWERS ARE:", end=" ")
        print(user_answers1)
        print()
        print("THE CORRECT ANSWERS ARE:", end=" ")
        print(correct_answers1)

    
        score1 = len(list(set(correct_answers1) & set(user_answers1)))
        print("YOUR SCORE IS:", end=" ")
        print(score1)


    elif command == "2":
        correct_answers2 = []
        user_answers2 = []
        for subtraction in range(2):
            import random
            number1 = random.randint(1,100)
            number2 = random.randint(1,100)
            print(number1, end=" ")
            print("-", end=" ")
            print(number2, end=": ")
    
            user_answer2 = int(input())

            correct_answer2 = number1 - number2
            correct_answers2.append(correct_answer2)
            user_answers2.append(user_answer2)


        print("YOUR ANSWERS ARE:", end=" ")
        print(user_answers2)
        print()
        print("THE CORRECT ANSWERS ARE:", end=" ")
        print(correct_answers2)

    
        score2 = len(list(set(correct_answers2) & set(user_answers2)))
        print("YOUR SCORE IS:", end=" ")
        print(score2)




    elif command == "3":
        correct_answers3 = []
        user_answers3 = []
        for multiplication in range(2):
            import random
            number1 = random.randint(1,100)
            number2 = random.randint(1,100)
            print(number1, end=" ")
            print("*", end=" ")
            print(number2, end=": ")
    
            user_answer3 = int(input())

            correct_answer3 = number1 * number2
            correct_answers3.append(correct_answer3)
            user_answers3.append(user_answer3)


        print("YOUR ANSWERS ARE:", end=" ")
        print(user_answers3)
        print()
        print("THE CORRECT ANSWERS ARE:", end=" ")
        print(correct_answers3)

    
        score3 = len(list(set(correct_answers3) & set(user_answers3)))
        print("YOUR SCORE IS:", end=" ")
        print(score3)

    else:
        break


    print("YOUR TOTAL SCORE IS:", end=" ")
    print(score1 + score2 + score3)