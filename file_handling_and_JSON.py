# open is used to open file documents
# it takes in 2 parametres ("The file url", "mode")
#It defaultly opens files as r(read only)
# (W)write mode is used to write to the file....it overwrites the file content
# (a) append adds to the existing content
# (x) is used for writing as well and will create the file if it dosent exist
#Os module can be used to access the file from anywhere
#   (.read) reads the entire document
#   (.readline()) reads only the first line of the document
#   (,readlines()) puts everyline of a document in a list
#when converting u use dumps but when editing u use dump



# To open a file
file = open("file.txt")


#             To write to a file
#.write() it writes o the file
#.write lines() writes a list of lines to the file

result = file.read()
print(result)

file.close()


#            ORRRRRRRRRRRR Using with keyword

with open("file.txt") as file:
    result = file.read()
    print(result)

with open("file.txt", "w") as file:
    file.write("\n You have edited your file \n")

with open("file.txt") as file:
    result = file.read()
    print(result)

with open("file.txt", "a") as file:
    file.write("You have added to your file \n")

with open("file.txt") as file:
    result = file.read()
    print(result)



# JSON can be used to store structured data in a file
#JSON.... JavaScript Object Notation  , Its similar to python dictionary
#All the keys must be in double quote

import json
data = {"Name":"Alice","Age": "25" }
result = json.dumps(data)
print(result)


with open("names.json", "w") as file:
    json.dump(data, file)

# #       To Read The File

with open("names.json", "r") as file:
    data = json.load(file)
    print(data)


# #     To Access Specific files
# name = data['Name']
# print(name)

