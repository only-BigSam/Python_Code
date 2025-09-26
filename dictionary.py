for this_code in range(6):
    dict1 = {
     "brand": "Ford",
     "model": "Mustang",
     "year": 1964,
    "colour": ["black", "orange", "green"]
    }
    dict2 = {
        "brand": "Chevrolet",
        "model" : "Camaro SS 1LE",
        "year": 2023,
        "colour": ["blue", "white", "white"]
    }
    dict3 = {
        "brand": "Dodge",
        "model" : "Charger R/T",
        "year": 1970,
        "colour": "black"
    }
    dictx = {
        "model" : "a",
        "year": "b",
        "colour": "c"
    }
    specs = dictx.keys()

    print(specs)

    print("The following above are the specs that will be provided for each brand")

    print("The brands are:")
    print("Ford")
    print("Chevrolet")
    print("Dodge")

    car = str(input("Type in the brand of car for the best reccomendation:"))

    if car == "Ford":
        print(dict1["model"]) ; print(dict1["year"]) ; print(dict1["colour"])

    elif car == "Chevrolet":
        print(dict2["model"]) ; print(dict2["year"]) ; print(dict2["colour"])


    elif car == "Dodge":
        print(dict3["model"]) ; print(dict3["year"]) ; print(dict3["colour"])

 
    print(type(dict))
