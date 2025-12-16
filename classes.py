# # classes
# class Person:
#     x = 5
#     anotherText = 'How are you?'
# print(Person.x)
# print(Person.anotherText)


# # __init__ method function
# class personal_Info:
#   def __init__(self, name, age):
#     self.name = name
#     self.age = age
#     # self.gender = gender

#     def __str__(self):
#         return f"{self.name}   ({self.age}) "

# info = personal_Info("John",  36 )
# print(info)

import datetime

class Person:
  def __init__(self, name, age):
    self.name = name
    self.age = age

  def __str__(self):
    return f"{self.name} is {self.age} years old."

p1 = Person("John", 36)

print(p1)

# Example of using datetime to get the current date and time
x = datetime.datetime.now()
print(x)

# Example of using datetime to format the date and time
formatted_date = x.strftime("%Y-%m-%d %H:%M:%S")        
print("Formatted date and time:", formatted_date)