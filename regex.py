#Its a sequence of character that defines a search pattern in a string

#The built in module is is re
# search()  returns the first match for a pattern
# match()  assumes the pattern shuld be the first in your string
# findall()  returns a list containing all the matches
# it takes in 2 parametres which is the pattern(What youre looking for) and string(where youre lookin for it at)

import re
phone = "08108522360"
search = re.search("223", phone)
print(search.group())
print(search.start())
print(search.end())

#Special characters: Are characters that read a different interpretation for regex when inputted into the search

#    "." means match any character except newline character tillthe line ends
#    "^" is used at the start of a string

#  "\n" indicates new line
#    "r" used to strip a string of any special thing
#  "$" fetches the string till a given index/integer
#    "*" 0 or more repitition
#    "+" 1 0r more occurence

#          Short hand in REGULAR EXPRESSIONS
#\d = match any digit(0-9)
#\D = match any non digit
#\w = matches letters, digits and underscores
#\W = matches everything that is not a letter, digit or underscore
#\s = whitespace(space, tab and newline)
# regex quantifier specifies how many values u want
#".....[]....." it specifies the kind of characters we want

m = "samueldaniel00f@outlook.com"

rg = re.match("^\D+\w+@\D+$", m)#The + brings in multiple and the @ brings in all the values till it's not found again

print(rg.group())