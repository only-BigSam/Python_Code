score = int(input("Enter your score: "))

if score >= 0 or score <= 44:
   print("You have an F")
elif score >= 45 or score <= 49:
    print("You have a D")
elif score >= 50 or score <= 59:
    print("You have a C")
elif score >= 60 or score <= 69:
    print("You have a B")
elif score >= 70 or score <=100:
    print("You have an A")