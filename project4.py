for code in range(10):    
    username = str(input("Type in your name: "))
    
    print()
    print("Welcome", end=" ")
    print(username, end=" ")
    print("to your average grading system")
    print()
    score1 = int(input("Enter your first subject score: "))
    print()
    score2 = int(input("Enter your second subject score: "))
    print()
    score3 = int(input("Enter your third subject score: "))

    semi_average = float(score1) + float(score2) + float(score3)

    average = semi_average / 3
    print()

    print("Your average score is: ", end="")

    print(average)

    print()

    if average < 50:
        print("FAIL")
    elif average >= 50 or average <= 79:
        print("PASS")
    elif average > 80:
        print("EXCELLENT")

    print()
    print()
    print("..........")
