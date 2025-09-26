# # # LIST - buit-in data type in python used in data collection or serve as data structure

# # # TO CREATE A LIST:


# # # is a collection of mutable item seperated by commas enclosed within a squarebarcket

# # fruit = ["mango", "pineapple", 10, 15.8, True, [1,2,3,4,5], "mango"]



# # print(fruit)

# # length = len(fruit)
# # print(type(fruit))


# # # ACCESSING LIST ITEM
# # # list_name[index_no]
# # print(fruit[1])


# # print(fruit[5][0])



# # # list_name[start_index:end_index]
# # print(fruit[0:3])



# # # item in structure = bool


# # if "mango" in fruit:
# #     print("Mango is a our favourite fruit")






# # fruit[0] = "Apple"

# # print(fruit)



# # fruit.insert(0, "Mango")

# # print(fruit)



# # fruit.append("Cat")

# # print(fruit)



# # for x in fruit:
# #   if type(x) == int:
# #     print(x)
# #     print("integer ia available in the List")
# #     break
  



# # #   LIST COMPREHENSION - is the shortest way to create a list
# # # [expression for syntax conditon(optional)]

# # new_list = [a for a in range(1,101) if a % 2 == 0]


# # # for num in range(1,101):
# # #    new_list.append(num)


# # print(new_list)


# # new_list.reverse()
# # print(new_list)




# T = (1,20.3, True, [1,2,3], ("Abpple", "Banana", "PineApple"), 20.3)

# print(len(T))

# # tuple()


# # ACCESSING TUPLE ITEM
# #tuple_name[index]

# T[3][0] = 10
# print(T)


# #ERROR
# # T[0] = "fhenix"

# # print(type(T))
# # new_L = list(T)
# # print(type(new_L))

# # new_L[0] = "fhenix"

# # T = tuple(new_L)
# # print(type(T))
# # print(T)



# thisset = {"apple", "banana", "cherry"}

# for x in thisset:
#   print(x)




# classes are blueprint for creating an object (attribute and methods for that class)


# name is an object of a class str

# name = "Samuel"


# another_name = "TEMI"

# another_name.upper()


# print(type(name))



class Grading:
  x = 5

  def __init__(self, name, age):
    self.name = name
    self.age = age


  def __str__(self):
    return self.name + " Grading Class Object"
  

  def grade(self, score):
    if score >= 70 and score <= 100:
      return "Your Grade is A"



a = Grading("student 1", 20)

b = Grading("student 2", 50)


# a_grade = a.grade()

print(a.name)

a.name = "No student"



print(a.name)
print(b.name)
