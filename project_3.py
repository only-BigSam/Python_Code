for code in range(20):
    burger = 5
    fries = 2
    drink = 1.5
    print()
    print()
    print()
    print("  ..........")
    username = str(input("TYPE IN YOUR NAME: "))
    print()
    print()
    print("WELCOME",  end=" ")
    print(username, end=" ")
    print("to TINARIES EATERY")

    print()

    print("THE AVAILABLE FAST-FOODS ARE AND THIER PRICES ARE:")

    print()

    print("1. BURGER..........$5")
    print("2. Fries..........$2")
    print("3. DRINK..........$1.50")

    print()

    print("WILL U LIKE THE BURGER: ")
    print()
    command = input("Y/N: ")

    if command == "Y" or command == "y":
        command2 = int(input("HOW MANY WOULD YOU LIKE TO ORDER: "))
        if command2 >= 1:
            print("YOUR BURGER IS ON THE WAY...")

        elif command2 <= 0:
            print("ONTO THE NEXT THEN")
    


    elif command == "N" or command == "n":
        pass

    print()

    print ("WILL U LIKE THE FRIES THEN?")
    print()
    command3 = input("Y/N: ")

    print()
    if command3 == "Y" or command3 == "y":
        command4 = int(input("HOW MANY WOULD YOU LIKE TO ORDER: "))
        if command4 >= 1:
            print("YOUR ", end="")
            print(command4, end=" ")
            print("FRIES", end=" ")
            print("IS ON THE WAY")

        elif command4 <= 0:
            print("ONTO THE NEXT THEN")


    elif command3 == "N" or command3 == "n":
        pass

    print()


    print ("WILL U LIKE A DRINK THEN?")
    print()
    command5 = input("Y/N: ")

    print()
    if command5 == "Y" or command5 == "y":
        command6 = int(input("HOW MANY WOULD YOU LIKE TO ORDER: "))
        if command6 >= 1:
            print("YOUR FRIES ARE ON THE WAY")
        elif command6 <= 0:
            print("ONTO THE NEXT THEN")


    elif command5 == "N" or command5 == "n":
        pass



    print()
    print()
    print("..........")

    print("YOUR FOOD IS ON THE WAY...")



    burger_total = burger * command2
    fries_total = fries * command4
    drink_total = drink * command6

    sum = burger_total + fries_total + drink_total

    if sum > 20:
        discount = (20/100) * sum
        discount_value = sum - discount
        print()
        print("HAVING A TOTAL OF OVER $20, WE'VE GIVEN U A 20% DISCOUNT")
        print()
        print()
        print("YOUR NEW TOTAL IS: ")
        print(discount_value)

    print("THANKYOU FOR YOUR PATRONAGE")
    print("COME BACK NEXT TIME")
    print()
    print("                                    SINCERELY TINARIES EATERY.....")