# Modules is a file containing your python instructions that can be importen into another python code

# Packages if a collection of modules

# import is the keyword used to access a module
#full importation, specific importation
#full importation is done by using "import followed by the module name"

#then the line needed is then summoned by calling the function e.g. module1.greeting(Sam)


#if theres a variable with the file name add as then a new name

#specific importation is done br using "from module name import "line"

#is used when importing modules that are built in: dir(module name)

#__builtins__:Statistic

import time
x = dir(time)  
print(x)

import json
x = dir(json)
print(x)
#to bring in third party modules, type in pip install module name

##Build a quiz that 